"""models.py

Model training and inference helpers.
"""
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

def train_rf(X_train, y_train, n_estimators=200, random_state=42):
    rf = RandomForestRegressor(n_estimators=n_estimators, random_state=random_state, n_jobs=-1)
    rf.fit(X_train, y_train)
    return rf

def evaluate_model(model, X, y):
    preds = model.predict(X)
    return {
        'mae': mean_absolute_error(y, preds),
        'rmse': mean_squared_error(y, preds, squared=False)
    }

def save_model(model, path):
    joblib.dump(model, path)

def load_model(path):
    return joblib.load(path)
