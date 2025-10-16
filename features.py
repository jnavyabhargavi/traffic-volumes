"""features.py

Feature engineering helpers: time features, lag creation, rolling windows.
"""
import pandas as pd

def add_time_features(df, ts_col='timestamp'):
    df = df.copy()
    df['hour'] = df[ts_col].dt.hour
    df['dayofweek'] = df[ts_col].dt.dayofweek
    df['is_weekend'] = df['dayofweek'].isin([5,6]).astype(int)
    df['month'] = df[ts_col].dt.month
    return df

def add_lag_features(df, group_col='junction_id', target_col='vehicle_count_hourly', lags=(1,24,168)):
    df = df.sort_values([group_col, 'timestamp']).copy()
    for lag in lags:
        df[f'lag_{lag}'] = df.groupby(group_col)[target_col].shift(lag)
    return df

def add_rolling_features(df, group_col='junction_id', target_col='vehicle_count_hourly', window=3):
    df = df.sort_values([group_col, 'timestamp']).copy()
    df[f'rolling_{window}'] = df.groupby(group_col)[target_col].shift(1).rolling(window=window).mean().reset_index(drop=True)
    return df
