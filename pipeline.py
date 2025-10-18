"""
traffic_forecast pipeline.py
Run as:
    python pipeline.py --input integrated_dataset_sample.csv --output model_output/
"""
import argparse
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.model_selection import TimeSeriesSplit
from sklearn.metrics import mean_absolute_error, mean_squared_error
import joblib
import lightgbm as lgb

def load_data(path):
    df = pd.read_csv(path, parse_dates=['timestamp'])
    return df

def preprocess(df):
    df = df.copy()
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values(['junction_id','timestamp'])
    df['hour'] = df['timestamp'].dt.hour
    df['dayofweek'] = df['timestamp'].dt.dayofweek
    df['is_weekend'] = (df['dayofweek'] >= 5).astype(int)
    # lags and rolling
    df['lag_1'] = df.groupby('junction_id')['traffic_volume'].shift(1)
    df['lag_24'] = df.groupby('junction_id')['traffic_volume'].shift(24)
    df['rolling_3'] = df.groupby('junction_id')['traffic_volume'].rolling(3).mean().reset_index(0,drop=True)
    df['rolling_24'] = df.groupby('junction_id')['traffic_volume'].rolling(24).mean().reset_index(0,drop=True)
    # fill
    df = df.fillna(method='ffill').fillna(method='bfill').fillna(0)
    return df

def train_model(df, output_dir):
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    features = ['hour','dayofweek','is_weekend','lag_1','lag_24','rolling_3','rolling_24','temperature_c','precipitation_mm','special_event']
    X = df[features]
    y = df['traffic_volume']
    # simple time series split
    tss = TimeSeriesSplit(n_splits=3)
    maes=[]
    rmses=[]
    best_model=None
    for train_idx, test_idx in tss.split(X):
        X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
        y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]
        lgb_train = lgb.Dataset(X_train, label=y_train)
        params = {'objective':'regression','metric':'rmse','verbosity':-1}
        model = lgb.train(params, lgb_train, num_boost_round=100)
        preds = model.predict(X_test)
        maes.append(mean_absolute_error(y_test, preds))
        rmses.append(mean_squared_error(y_test, preds, squared=False))
        best_model=model
    print("CV MAE: ", sum(maes)/len(maes))
    print("CV RMSE: ", sum(rmses)/len(rmses))
    joblib.dump(best_model, Path(output_dir)/"lgb_model.joblib")
    return best_model

def main(args):
    df = load_data(args.input)
    df_p = preprocess(df)
    model = train_model(df_p, args.output)
    print("Model saved to", args.output)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    main(args)
