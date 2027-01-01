"""
Model top-k versus random, 20-day momentum and low volatility on the same dates,
the same candidate pool and the same 0.3% round-trip cost.

  legacy:  price-candidate evaluations, next-open entry net returns (T1, T5),
           model order = candidate_rank (1 = best).
  ML beta: original next-open forecasts, net_return_proxy (fifth close / next
           open - 1 - 0.3%), model order = frozen probability_above_cost.
Reports are dated and written once; nothing here changes a model or a pick.
"""
from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd  # noqa: E402

from src.evaluation.baseline_comparison import compare_selectors  # noqa: E402
from src.evaluation.execution_adjusted import ROUND_TRIP_COST, add_open_entry_columns  # noqa: E402
from src.evaluation.metrics import dedupe_evaluations  # noqa: E402

PREDICTIONS_DIR = Path("data/predictions")
REPORT_DIR = Path("reports/daily_review")
LEGACY_KS = (10, 20)
ML_KS = (5, 20)


def read_all_csv(directory: Path, pattern: str) -> pd.DataFrame:
    frames = [pd.read_csv(path, low_memory=False).assign(source_file=str(path)) for path in sorted(directory.glob(pattern))]
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def legacy_comparison(evaluations: pd.DataFrame) -> dict:
    unique = dedupe_evaluations(evaluations, key_column="baseline_comparison_key")
    adjusted = add_open_entry_columns(unique)
    results = {}
    for h in (1, 5):
        for k in LEGACY_KS:
            results[f"t{h}_top{k}"] = compare_selectors(adjusted, f"open_entry_net_return_t{h}", "candidate_rank", k,
                                                        score_ascending=True)
    return dict(scope="legacy_price_candidates", cost_assumption=ROUND_TRIP_COST,
                entry="next session open", model_order="candidate_rank ascending", results=results)


def ml_comparison(graded: pd.DataFrame, features: pd.DataFrame) -> dict:
    """graded: original forecasts with net_return_proxy; features: stock_code, signal_date, return_20d, volatility_20d."""
    frame = graded.copy()
    frame["signal_date"] = pd.to_datetime(frame.signal_date)
    features = features[["stock_code", "signal_date", "return_20d", "volatility_20d"]].copy()
    features["signal_date"] = pd.to_datetime(features.signal_date)
    frame = frame.merge(features, on=["stock_code", "signal_date"], how="left", validate="1:1")
    results = {f"top{k}": compare_selectors(frame, "net_return_proxy", "probability_above_cost", k) for k in ML_KS}
    return dict(scope="ml_beta_original_forecasts", cost_assumption=ROUND_TRIP_COST,
                entry="next session open, exit fifth session close", model_order="frozen probability descending",
                feature_note="return_20d/volatility_20d read from the current completed history (adjusted prices)",
                results=results)


def render_markdown(title: str, payload: dict) -> str:
    lines = [f"# {title}", "", f"Cost {payload['cost_assumption']:.1%} round trip for every selector. "
             "Same dates, same candidate pool. Differences use a 5-date block bootstrap. Research comparison only.", ""]
    for name, r in payload["results"].items():
        lines += [f"## {name} (dates {r['dates']}, skipped {r['dates_skipped']}, mean pool {r['mean_pool_size']})", "",
                  "| Selector | Mean daily net return | Mean daily success rate |", "|---|---:|---:|"]
        for selector, m in r["selectors"].items():
            lines.append(f"| {selector} | {m['mean_daily_net_return']:.4%} | {m['mean_daily_success_rate']:.2%} |")
        lines += ["", "| Model minus | Mean | Lower 95 | Upper 95 |", "|---|---:|---:|---:|"]
        for other, d in r["model_minus"].items():
            fmt = lambda v: "n/a" if v is None else f"{v:.4%}"  # noqa: E731
            lines.append(f"| {other} | {fmt(d['mean'])} | {fmt(d['lower_95'])} | {fmt(d['upper_95'])} |")
        lines.append("")
    return "\n".join(lines)


def write_once(payload: dict, json_path: Path, md_path: Path | None = None, title: str = "") -> bool:
    if json_path.exists():
        return False
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if md_path is not None and not md_path.exists():
        md_path.write_text(render_markdown(title, payload), encoding="utf-8")
    return True


def write_ml_baselines(history, ledger_dir, report_dir, now) -> dict | None:
    from src.crawler.market_clock import completed_price_cutoff
    from src.evaluator.forecast_grade_archive import latest_evaluation
    from src.models.next_open_price_model import load_inputs
    graded, _ = latest_evaluation(ledger_dir)
    if graded is None:
        return None
    inputs, _ = load_inputs(history, completed_price_cutoff(now))
    payload = ml_comparison(graded, inputs)
    payload["generated_at"] = now.isoformat()
    write_once(payload, Path(report_dir) / f"{now:%Y-%m-%d}_ml_next_open_baselines.json")
    return payload


def verdict(diff: dict) -> str:
    lower, upper = diff.get("lower_95"), diff.get("upper_95")
    if lower is None or upper is None:
        return "구간 없음"
    if lower > 0:
        return "우위"
    if upper < 0:
        return "열위"
    return "구분 안 됨"


def summary_line(payload: dict, key: str = "t1_top10") -> str | None:
    """One Korean sentence for the dashboard; None when the comparison is missing."""
    result = (payload or {}).get("results", {}).get(key)
    if not result or not result.get("model_minus"):
        return None
    names = {"random": "무작위", "low_vol": "저변동성", "momentum": "20일 모멘텀"}
    parts = []
    for other in ("random", "low_vol", "momentum"):
        d = result["model_minus"].get(other)
        if d is None:
            continue
        interval = ("" if d["lower_95"] is None else
                    f" [{d['lower_95'] * 100:+.2f}, {d['upper_95'] * 100:+.2f}]")
        parts.append(f"{names[other]} 대비 {verdict(d)} ({d['mean'] * 100:+.2f}%p{interval})")
    horizon, top = key.split("_")
    return (f"단순 기준 비교 ({horizon.upper()}, 상위 {top[3:]}개, 같은 날짜·같은 후보·비용 0.3%, "
            f"{result['dates']}개 신호일): " + ", ".join(parts))


def latest_legacy_line(report_dir: Path = REPORT_DIR) -> str | None:
    paths = sorted(Path(report_dir).glob("*_legacy_baseline_comparison.json"))
    if not paths:
        return None
    try:
        return summary_line(json.loads(paths[-1].read_text(encoding="utf-8")))
    except (ValueError, KeyError, TypeError):
        return None


def main():
    evaluations = read_all_csv(PREDICTIONS_DIR, "price_candidate_evaluation_*.csv")
    if evaluations.empty:
        print("No price candidate evaluations; baseline comparison skipped.")
        return
    payload = legacy_comparison(evaluations)
    payload["generated_at"] = datetime.now().isoformat()
    today = datetime.today().strftime("%Y-%m-%d")
    written = write_once(payload, REPORT_DIR / f"{today}_legacy_baseline_comparison.json",
                         REPORT_DIR / f"{today}_legacy_baseline_comparison.md",
                         "Legacy Candidates vs Simple Selectors")
    print("Baseline comparison written." if written else "Baseline comparison for today already exists; kept.")


if __name__ == "__main__":
    main()
