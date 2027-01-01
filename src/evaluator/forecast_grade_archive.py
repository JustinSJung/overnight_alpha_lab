"""
Durable per-case grades of original next-open forecasts, plus a probability calibration table.

The learning cycle writes its graded ledger to data/predictions (git-ignored),
so case-level outcomes were lost after every CI run. This module copies each
signal date's grades into data/forecast_grades/v1 once every case of that date
is final (no case still awaiting future sessions). An archived file is never
overwritten; a later regrade that disagrees is only counted.

The calibration table uses fixed, pre-declared probability bins. Observed rates
carry a date-block bootstrap interval because same-day cases and overlapping
five-session outcomes are not independent.
"""
from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import re

import numpy as np
import pandas as pd

from src.crawler.market_clock import KST
from src.models.relative_price_selection import block_interval

EVALUATION_NAME = re.compile(r'ml_next_open_system_evaluation_[0-9]{8}\.csv')
PENDING = 'awaiting_future_sessions'
FIELDS = ['prediction_id', 'stock_code', 'signal_date', 'recorded_at', 'model_trained_at', 'model_dataset_sha256',
          'target_version', 'probability_above_cost', 'validation_base_rate', 'fixed_policy_selected',
          'entry_date', 'target_date', 'label_status', 'target_return', 'net_return_proxy', 'target']
BIN_EDGES = (0.0, .30, .35, .40, .45, .50, .55, .60, 1.0)  # fixed before looking at outcomes


def latest_evaluation(ledger_dir):
    paths = sorted(p for p in Path(ledger_dir).glob('ml_next_open_system_evaluation_*.csv')
                   if EVALUATION_NAME.fullmatch(p.name))
    if not paths:
        return None, None
    return pd.read_csv(paths[-1], dtype={'stock_code': str}), paths[-1].name


def archive_final_dates(graded, out_dir):
    """Write one file per fully final signal date; never overwrite. Returns (written, unchanged, changed)."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    missing = [c for c in FIELDS if c not in graded.columns]
    if missing:
        raise ValueError('Graded ledger lacks required columns: ' + ', '.join(missing))
    written, unchanged, changed = [], 0, 0
    frame = graded[FIELDS].copy()
    frame['signal_date'] = pd.to_datetime(frame.signal_date)
    for day, part in frame.groupby('signal_date', sort=True):
        if part.label_status.astype(str).eq(PENDING).any():
            continue
        part = part.sort_values('stock_code').assign(signal_date=day.strftime('%Y-%m-%d'))
        path = out_dir / f'ml_next_open_graded_{day:%Y%m%d}.csv'
        if path.exists():
            old = pd.read_csv(path, dtype={'stock_code': str}).set_index('prediction_id')
            new = part.set_index('prediction_id')
            same = (old.index.sort_values().equals(new.index.sort_values())
                    and old.loc[new.index, 'target'].fillna(-1).eq(new.target.fillna(-1)).all())
            unchanged, changed = unchanged + bool(same), changed + (not same)
            continue
        with path.open('x', encoding='utf-8') as handle:
            part.to_csv(handle, index=False)
        written.append(path.name)
    return written, unchanged, changed


def read_archive(out_dir):
    paths = sorted(Path(out_dir).glob('ml_next_open_graded_[0-9]*.csv'))
    if not paths:
        return pd.DataFrame(columns=FIELDS)
    return pd.concat([pd.read_csv(p, dtype={'stock_code': str}) for p in paths], ignore_index=True)


def calibration_table(graded, edges=BIN_EDGES):
    resolved = graded[graded.target.notna()].copy()
    if resolved.empty:
        return pd.DataFrame(columns=['bin', 'cases', 'signal_dates', 'mean_probability', 'observed_rate',
                                     'observed_lower_95', 'observed_upper_95', 'observed_minus_predicted'])
    resolved['bin'] = pd.cut(resolved.probability_above_cost.astype(float), bins=list(edges), include_lowest=True)
    rows = []
    for interval, part in resolved.groupby('bin', observed=False):
        if part.empty:
            rows.append(dict(bin=str(interval), cases=0, signal_dates=0))
            continue
        daily = part.groupby('signal_date').target.mean()
        bounds = block_interval(daily.to_numpy())
        rows.append(dict(bin=str(interval), cases=len(part), signal_dates=int(daily.size),
                         mean_probability=float(part.probability_above_cost.mean()),
                         observed_rate=float(part.target.mean()),
                         observed_lower_95=bounds['lower'], observed_upper_95=bounds['upper'],
                         observed_minus_predicted=float(part.target.mean() - part.probability_above_cost.mean())))
    return pd.DataFrame(rows)


def calibration_summary(graded):
    resolved = graded[graded.target.notna()]
    if resolved.empty:
        return dict(resolved_cases=0)
    table = calibration_table(graded)
    filled = table[table.cases > 0]
    ece = float((filled.cases * filled.observed_minus_predicted.abs()).sum() / filled.cases.sum())
    return dict(resolved_cases=int(len(resolved)), signal_dates=int(resolved.signal_date.nunique()),
                mean_probability=float(resolved.probability_above_cost.mean()),
                observed_rate=float(resolved.target.mean()),
                observed_minus_predicted=float(resolved.target.mean() - resolved.probability_above_cost.mean()),
                expected_calibration_error=ece, bins=list(BIN_EDGES))


def update_archive(ledger_dir, out_dir, report_dir, now=None):
    now = now or datetime.now(KST)
    graded, source = latest_evaluation(ledger_dir)
    status = dict(schema='forecast_grade_archive_v1', generated_at=now.isoformat(), source=source,
                  written=[], unchanged_dates=0, changed_after_archive_dates=0)
    if graded is not None:
        written, unchanged, changed = archive_final_dates(graded, out_dir)
        status.update(written=written, unchanged_dates=unchanged, changed_after_archive_dates=changed)
    archive = read_archive(out_dir)
    status['archived_dates'] = int(archive.signal_date.nunique()) if not archive.empty else 0
    status['calibration'] = calibration_summary(archive) if not archive.empty else dict(resolved_cases=0)
    report_dir = Path(report_dir)
    table_path = report_dir / f'{now:%Y-%m-%d}_ml_next_open_calibration.csv'
    if not archive.empty and not table_path.exists():
        calibration_table(archive).to_csv(table_path, index=False)
    status_path = report_dir / f'{now:%Y-%m-%d}_ml_next_open_calibration.json'
    if not status_path.exists():
        status_path.write_text(json.dumps(status, ensure_ascii=False, indent=2, default=_plain) + '\n', encoding='utf-8')
    return status


def _plain(value):
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, (np.floating,)):
        return float(value)
    raise TypeError(type(value).__name__)
