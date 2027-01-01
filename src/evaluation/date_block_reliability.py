"""
Reliability score that respects dependence between cases.

Wilson bounds treat every case as an independent coin flip, but dozens of
candidates share a signal date (common market moves) and multi-session
outcomes overlap in time. Here each signal date contributes one number (its
success rate), and the lower 95% bound of the mean daily success rate comes
from a circular 5-date block bootstrap (same routine as the ML beta reports).
The score targets the mean DAILY success rate, not the pooled case rate.
Fewer than 20 dates gives no bound (None), never a guess.
"""

import pandas as pd

from src.evaluation.metrics import RESULT_FAILURE, RESULT_SUCCESS
from src.models.relative_price_selection import block_interval


def case_dates(df: pd.DataFrame, columns=("signal_date", "candidate_date")) -> pd.Series:
    dates = pd.Series(pd.NaT, index=df.index)
    for column in columns:
        if column in df.columns:
            dates = dates.fillna(pd.to_datetime(df[column].astype(str).str[:10], errors="coerce"))
    return dates


def date_block_reliability(df: pd.DataFrame, results: pd.Series, samples=5000, block=5, seed=42) -> dict:
    known = results.isin([RESULT_SUCCESS, RESULT_FAILURE])
    dates = case_dates(df).reindex(results.index)
    usable = known & dates.notna()
    daily = results[usable].eq(RESULT_SUCCESS).groupby(dates[usable]).mean().sort_index()
    if daily.empty:
        return {"score": None, "daily_mean_rate": None, "dates": 0, "cases": 0, "cases_without_date": int((known & dates.isna()).sum())}
    bounds = block_interval(daily.to_numpy(dtype=float), samples=samples, block=block, seed=seed)
    return {
        "score": None if bounds["lower"] is None else bounds["lower"] * 100,
        "upper": None if bounds["upper"] is None else bounds["upper"] * 100,
        "daily_mean_rate": float(daily.mean()) * 100,
        "dates": int(daily.size),
        "cases": int(usable.sum()),
        "cases_without_date": int((known & dates.isna()).sum()),
    }
