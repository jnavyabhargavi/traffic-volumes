"""
data_processing.py

Functions to load data, clean timestamps, merge weather/events, and produce a tidy dataframe.
"""
import pandas as pd
from typing import List

def load_traffic_csv(path: str, parse_dates=['timestamp']) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=parse_dates)
    return df

def resample_hourly(df: pd.DataFrame, time_col='timestamp', agg_cols=None) -> pd.DataFrame:
    df = df.set_index(time_col)
    if agg_cols is None:
        agg_cols = [c for c in df.columns if c != 'junction_id']
    # keep junction_id by groupby
    out = df.groupby('junction_id').resample('H').mean().reset_index()
    return out

def merge_weather(df: pd.DataFrame, weather_df: pd.DataFrame, on_time='timestamp') -> pd.DataFrame:
    # Assumes weather_df has timestamp and location or is global
    w = weather_df.copy()
    if 'timestamp' in w.columns:
        w = w.set_index('timestamp').resample('H').ffill().reset_index()
    merged = pd.merge(df, w, on='timestamp', how='left')
    return merged
