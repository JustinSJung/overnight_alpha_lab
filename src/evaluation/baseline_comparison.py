"""
Compare a model's daily top-k against simple selectors on the SAME dates, the
SAME candidate pool and the SAME cost-adjusted outcome.

Selectors, each picking k names per signal date from one shared pool:
  model      k best by the model's own score
  random     mean of fixed-seed random draws (seeds are fixed in advance, never searched)
  momentum   k highest return_20d
  low_vol    k lowest volatility_20d
  pool       equal-weight whole pool (reference)
A row enters the pool only when its outcome, model score and both simple
features are all known and volatility_20d > 0, so every selector chooses from
identical names. A flat 20-day price (zero volatility) usually means no
trading (e.g. a halt); such names cannot be bought at the open and would make
"lowest volatility" pick untradeable names, so they are excluded for EVERY
selector (require_traded=False disables this).
Dates with fewer than k pool names are skipped and counted. Differences are
reported per signal date with a 5-date circular block bootstrap interval.
No parameter here is tuned on outcomes.
"""

import numpy as np
import pandas as pd

from src.models.relative_price_selection import block_interval

SELECTORS = ("model", "random", "momentum", "low_vol", "pool")
RANDOM_REPLICATES = 100
RANDOM_SEED_START = 42


def _pick_mean(part: pd.DataFrame, column: str, k: int, ascending: bool, outcome: str) -> float:
    return float(part.sort_values([column, "stock_code"], ascending=[ascending, True]).head(k)[outcome].mean())


def daily_selector_outcomes(frame: pd.DataFrame, outcome: str, score: str, k: int, score_ascending: bool = False,
                            date_column: str = "signal_date", replicates: int = RANDOM_REPLICATES,
                            require_traded: bool = True) -> tuple[pd.DataFrame, int]:
    needed = [date_column, "stock_code", outcome, score, "return_20d", "volatility_20d"]
    missing = [c for c in needed if c not in frame.columns]
    if missing:
        raise ValueError("Comparison needs columns: " + ", ".join(missing))
    if k < 1 or replicates < 1:
        raise ValueError("Invalid k or replicate count.")
    data = frame[needed].copy()
    for column in [outcome, score, "return_20d", "volatility_20d"]:
        data[column] = pd.to_numeric(data[column], errors="coerce")
    data[date_column] = pd.to_datetime(data[date_column].astype(str).str[:10], errors="coerce")
    data = data.dropna()
    if require_traded:
        data = data[data.volatility_20d > 0]
    rows, skipped = [], 0
    for day, part in data.groupby(date_column, sort=True):
        if len(part) < k:
            skipped += 1
            continue
        values = part[outcome].to_numpy(dtype=float)
        draws = []
        for replicate in range(replicates):
            seed = np.random.SeedSequence([RANDOM_SEED_START + replicate, int(day.strftime("%Y%m%d"))])
            draws.append(values[np.random.default_rng(seed).permutation(len(values))[:k]].mean())
        rows.append({
            "signal_date": day, "pool_size": len(part),
            "model": _pick_mean(part, score, k, score_ascending, outcome),
            "random": float(np.mean(draws)),
            "momentum": _pick_mean(part, "return_20d", k, False, outcome),
            "low_vol": _pick_mean(part, "volatility_20d", k, True, outcome),
            "pool": float(values.mean()),
        })
    return pd.DataFrame(rows), skipped


def compare_selectors(frame: pd.DataFrame, outcome: str, score: str, k: int, score_ascending: bool = False,
                      success_threshold: float = 0.0, require_traded: bool = True) -> dict:
    """outcome must already be net of the shared cost; success = outcome > success_threshold."""
    daily, skipped = daily_selector_outcomes(frame, outcome, score, k, score_ascending, require_traded=require_traded)
    hits, _ = daily_selector_outcomes(
        frame.assign(**{outcome: (pd.to_numeric(frame[outcome], errors="coerce") > success_threshold)
                        .where(pd.to_numeric(frame[outcome], errors="coerce").notna()).astype(float)}),
        outcome, score, k, score_ascending, require_traded=require_traded)
    result = {"k": k, "require_traded": require_traded, "outcome": outcome, "score": score, "dates": int(len(daily)), "dates_skipped": skipped,
              "mean_pool_size": float(daily.pool_size.mean()) if len(daily) else None, "selectors": {}, "model_minus": {}}
    if daily.empty:
        return result
    for name in SELECTORS:
        result["selectors"][name] = {"mean_daily_net_return": float(daily[name].mean()),
                                     "mean_daily_success_rate": float(hits[name].mean())}
    for name in ("random", "momentum", "low_vol", "pool"):
        diff = (daily["model"] - daily[name]).to_numpy(dtype=float)
        bounds = block_interval(diff)
        result["model_minus"][name] = {"mean": bounds["mean"], "lower_95": bounds["lower"], "upper_95": bounds["upper"]}
    return result
