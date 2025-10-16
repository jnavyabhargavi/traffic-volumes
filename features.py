"""
features.py

Feature engineering: time features, lag features, rolling stats, categorical encodings.
"""
import pandas as pd
import numpy as np
from typing import List

def create_time_features(df: pd.DataFrame, time_col='timestamp') -> pd.DataFrame:
    df['hour'] = df[time_col].dt.hour
    df['dayofweek'] = df[time_col].dt.dayofweek
    df['is_weekend'] = df['dayofweek'].isin([5,6]).astype(int)
    df['month'] = df[time_col].dt.month
    df['day'] = df[time_col].dt.day
    return df

def create_lag_features(df: pd.DataFrame, target_col='traffic_volume', lags: List[int]=[1,24,168]) -> pd.DataFrame:
    df = df.sort_values(['junction_id','timestamp'])
    for lag in lags:
        df[f'{target_col}_lag_{lag}'] = df.groupby('junction_id')[target_col].shift(lag)
    return df

def create_rolling_features(df: pd.DataFrame, target_col='traffic_volume', windows: List[int]=[3,24,168]) -> pd.DataFrame:
    df = df.sort_values(['junction_id','timestamp'])
    for w in windows:
        df[f'{target_col}_roll_mean_{w}'] = df.groupby('junction_id')[target_col].shift(1).rolling(window=w, min_periods=1).mean().reset_index(level=0, drop=True)
        df[f'{target_col}_roll_std_{w}'] = df.groupby('junction_id')[target_col].shift(1).rolling(window=w, min_periods=1).std().reset_index(level=0, drop=True)
    return df
