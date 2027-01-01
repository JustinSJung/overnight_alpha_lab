"""
Success rates with and without cases whose prices are missing.

Excluding missing-price cases flatters results when those cases are halted or
delisted stocks, so both readings are reported side by side:
  - excluding:        success / resolved
  - as failure:       success / (resolved + unavailable)
Cases still waiting for future sessions are neither; they are only counted.
Reasons are kept as recorded; nothing is inferred about corporate actions.
"""

import pandas as pd

from src.evaluation.metrics import RESULT_FAILURE, RESULT_SUCCESS, direction_series, success_series

ML_PENDING_STATE = "awaiting_future_sessions"
ML_RESOLVED_STATE = "resolved"


def _rates(success: int, resolved: int, unavailable: int) -> dict:
    return {
        "success_rate_excluding_unavailable": success / resolved if resolved else None,
        "success_rate_unavailable_as_failure": success / (resolved + unavailable) if resolved + unavailable else None,
    }


def ml_availability_summary(graded: pd.DataFrame) -> dict:
    """graded: original next-open forecasts with target (1/0/NaN) and label_status."""
    if graded is None or graded.empty:
        return {"resolved_cases": 0, "success_count": 0, "unavailable_cases": 0, "pending_cases": 0,
                "unavailable_by_reason": {}, **_rates(0, 0, 0)}
    resolved = graded.target.notna()
    pending = graded.label_status.astype(str).eq(ML_PENDING_STATE) & ~resolved
    unavailable = ~resolved & ~pending
    success = int(graded.target.eq(1).sum())
    reasons = graded.loc[unavailable, "label_status"].fillna("unknown").astype(str).value_counts()
    return {
        "resolved_cases": int(resolved.sum()), "success_count": success,
        "unavailable_cases": int(unavailable.sum()), "pending_cases": int(pending.sum()),
        "unavailable_by_reason": {str(k): int(v) for k, v in reasons.items()},
        **_rates(success, int(resolved.sum()), int(unavailable.sum())),
    }


def legacy_availability_summary(df: pd.DataFrame, result_column: str = "success_close_t1") -> dict:
    """Legacy candidate evaluations: data_unavailable rows with a buy/avoid direction count as unavailable."""
    if df.empty:
        return {"resolved_cases": 0, "success_count": 0, "unavailable_cases": 0,
                "unavailable_by_reason": {}, **_rates(0, 0, 0)}
    result = success_series(df, result_column) if result_column.startswith("success_close") else df[result_column].astype(str)
    resolved = result.isin([RESULT_SUCCESS, RESULT_FAILURE])
    state = df.get("evaluation_state", pd.Series("", index=df.index)).astype(str)
    directed = direction_series(df).reindex(df.index).isin(["buy", "avoid"])
    unavailable = state.eq("data_unavailable") & directed & ~resolved
    success = int(result.eq(RESULT_SUCCESS).sum())
    reasons = df.get("reason_code", pd.Series("unknown", index=df.index))[unavailable].fillna("unknown").astype(str).value_counts()
    return {
        "resolved_cases": int(resolved.sum()), "success_count": success,
        "unavailable_cases": int(unavailable.sum()),
        "unavailable_by_reason": {str(k): int(v) for k, v in reasons.items()},
        **_rates(success, int(resolved.sum()), int(unavailable.sum())),
    }
