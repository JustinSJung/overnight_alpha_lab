"""
Execution-adjusted reading of legacy price-candidate evaluations.

The legacy evaluator measures returns from the signal-day close, a price that
is only known after the signal is formed and cannot be traded on. This module
re-expresses the same outcomes from the NEXT session's open, net of a fixed
round-trip cost, as ADDITIONAL columns. Existing columns are never changed.

Both legacy return columns share the signal-day close as base:
    next_open_return   = open[t+1] / close[t] - 1
    close_t{h}_return  = close[t+h] / close[t] - 1
so close[t+h] / open[t+1] - 1 = (1 + close_t{h}_return) / (1 + next_open_return) - 1.
Stored legacy returns are rounded to 4 decimals, so historical re-derivations
carry up to ~1e-4 rounding error; new evaluations record exact values.

If the next open is missing, nothing is estimated: the row stays pending.
"""

import pandas as pd

from src.evaluation.metrics import RESULT_FAILURE, RESULT_PENDING, RESULT_SUCCESS, direction_series

ROUND_TRIP_COST = 0.003  # same fixed assumption as the ML beta target (next_open_dataset.py)
HORIZONS = (1, 3, 5)
# Review flag only: a one-session move of about +/-29.5% from the prior close is
# treated as "probably at the daily price limit". Not an exchange-rule assertion.
LIMIT_MOVE_FLAG = 0.295
LEGACY_EXECUTION_NOTE = "Signal-day close entry: not executable, reference only"
LEGACY_EXECUTION_NOTE_KO = "신호 당일 종가 진입(체결 불가 가정), 참고용"


def _numeric(df: pd.DataFrame, column: str) -> pd.Series:
    if column not in df.columns:
        return pd.Series(float("nan"), index=df.index)
    return pd.to_numeric(df[column], errors="coerce")


def classify_net(net: pd.Series, direction: pd.Series) -> pd.Series:
    """buy: success when the net return is positive; avoid: success when buying would have lost after cost."""
    result = pd.Series(RESULT_PENDING, index=net.index, dtype=object)
    known = net.notna()
    buy = direction.eq("buy") & known
    avoid = direction.eq("avoid") & known
    result[buy] = net[buy].gt(0).map({True: RESULT_SUCCESS, False: RESULT_FAILURE})
    result[avoid] = net[avoid].lt(0).map({True: RESULT_SUCCESS, False: RESULT_FAILURE})
    return result


def add_open_entry_columns(df: pd.DataFrame, cost: float = ROUND_TRIP_COST) -> pd.DataFrame:
    """Return a copy with open-entry columns; exact columns already present are kept, gaps are derived."""
    if not 0 <= cost < 1:
        raise ValueError("Invalid round-trip cost.")
    out = df.copy()
    if out.empty:
        return out
    next_open = _numeric(out, "next_open_return")
    valid_open = next_open.gt(-1)
    direction = direction_series(out).reindex(out.index)
    if "evaluation_state" in out.columns:
        # The legacy grader pins direction to the INITIAL action; HOLD rows are
        # not scored there, so they are not scored here either.
        direction = direction.where(out["evaluation_state"].astype(str).ne("not_scored"))
    for h in HORIZONS:
        column = f"open_entry_return_t{h}"
        derived = ((1 + _numeric(out, f"close_t{h}_return")) / (1 + next_open) - 1).where(valid_open)
        exact = _numeric(out, column)
        gross = exact.where(exact.notna(), derived)
        out[column] = gross
        out[f"open_entry_net_return_t{h}"] = gross - cost
        out[f"success_open_net_t{h}"] = classify_net(gross - cost, direction)
    out["open_entry_cost_assumption"] = cost
    out["open_entry_direction"] = direction
    out["entry_limit_up_flag"] = next_open.ge(LIMIT_MOVE_FLAG)
    out["day1_limit_down_flag"] = _numeric(out, "next_close_return").le(-LIMIT_MOVE_FLAG)
    return out


def open_entry_summary(df: pd.DataFrame, horizon: int = 1, direction: str | None = None,
                       cost: float = ROUND_TRIP_COST) -> dict:
    """Counts for one horizon (optionally one direction); rows without a next open stay pending, never estimated."""
    if df.empty:
        return {"evaluated_count": 0, "success_count": 0, "failure_count": 0, "pending_count": 0,
                "success_rate": None, "entry_limit_up_flags": 0, "day1_limit_down_flags": 0}
    adjusted = add_open_entry_columns(df, cost=cost)
    if direction is not None:
        adjusted = adjusted[adjusted["open_entry_direction"].eq(direction)]
    result = adjusted[f"success_open_net_t{horizon}"]
    success = int(result.eq(RESULT_SUCCESS).sum())
    failure = int(result.eq(RESULT_FAILURE).sum())
    evaluated = success + failure
    scored = result.isin([RESULT_SUCCESS, RESULT_FAILURE])
    return {
        "evaluated_count": evaluated,
        "success_count": success,
        "failure_count": failure,
        "pending_count": int(result.eq(RESULT_PENDING).sum()),
        "success_rate": round(success / evaluated * 100, 2) if evaluated else None,
        "entry_limit_up_flags": int(adjusted.loc[scored, "entry_limit_up_flag"].sum()),
        "day1_limit_down_flags": int(adjusted.loc[scored, "day1_limit_down_flag"].sum()),
    }
