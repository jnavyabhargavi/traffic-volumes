"""
models.py

Functions to train and evaluate models:
- baseline linear model
- tree-based (XGBoost/LightGBM)
- LSTM example (Keras) for sequence modeling
"""
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib

def train_baseline_lr(X_train, y_train):
    lr = LinearRegression()
    lr.fit(X_train, y_train)
    return lr

def evaluate_model(model, X, y):
    preds = model.predict(X)
    mae = mean_absolute_error(y, preds)
    rmse = mean_squared_error(y, preds, squared=False)
    r2 = r2_score(y, preds)
    return {'mae': mae, 'rmse': rmse, 'r2': r2}

def train_gbt(X_train, y_train, params=None):
    params = params or {}
    gbt = GradientBoostingRegressor(**params)
    gbt.fit(X_train, y_train)
    return gbt

def save_model(model, path):
    joblib.dump(model, path)
