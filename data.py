"""data_processing.py

Utility functions to load raw CSVs and aggregate to hourly.
"""
from pathlib import Path
import pandas as pd

def load_raw_csvs(raw_dir):
    raw_dir = Path(raw_dir)
    files = list(raw_dir.glob('*.csv'))
    dfs = []
    for f in files:
        df = pd.read_csv(f)
        df['source_file'] = f.name
        dfs.append(df)
    if len(dfs) == 0:
        return pd.DataFrame()
    return pd.concat(dfs, ignore_index=True)

def canonicalize(df, rename_map=None, ts_col='timestamp'):
    df = df.copy()
    df.columns = [c.strip().lower() for c in df.columns]
    if rename_map:
        df = df.rename(columns=rename_map)
    if ts_col in df.columns:
        df[ts_col] = pd.to_datetime(df[ts_col], errors='coerce')
    return df

def aggregate_hourly(df, ts_col='timestamp', id_col='junction_id', count_col='vehicle_count'):
    df = df.copy()
    if ts_col not in df.columns:
        raise ValueError(f"Timestamp column {ts_col} not found")
    df['ts_hour'] = df[ts_col].dt.floor('H')
    hourly = (
        df.groupby([id_col, 'ts_hour'])[count_col]
        .sum()
        .reset_index()
        .rename(columns={'ts_hour':'timestamp', count_col:'vehicle_count_hourly'})
    )
    return hourly
