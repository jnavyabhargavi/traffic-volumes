# Design Document — Traffic Forecasting Pipeline

## Goals
- Predict hourly traffic volumes per junction.
- Use historical traffic, weather, and events to improve accuracy.
- Provide reproducible pipeline and model artifacts.

## Architecture
1. **Ingest**
   - Traffic CSVs (timestamp, junction_id, vehicle_count, avg_speed, occupancy, etc.)
   - Weather API for hourly historical weather (temperature, precipitation, wind, visibility)
   - Event calendar/scrape for special-event flags

2. **Transform**
   - Align timestamps to hourly bins (UTC or local timezone).
   - Impute missing values; forward/backward fill where appropriate.
   - Feature engineering:
     - Temporal features: hour, day-of-week, is_weekend, holidays, month, is_peak
     - Rolling aggregates: lag volumes (1h, 24h), rolling mean/std (3h, 24h)
     - Weather features: temperature, precipitation, wind speed, humidity
     - Event features: binary event flag, event_type, expected_attendance

3. **Model**
   - Baseline: persistence model (y_t = y_{t-24}).
   - Machine learning models: LightGBM / XGBoost / RandomForest for tabular forecasting.
   - Advanced: sequence models (LSTM/Transformer) for capturing temporal dependencies.
   - Multi-output / per-junction models vs global model with junction embedding.

4. **Evaluation**
   - Metrics: MAE, RMSE, MAPE, and per-junction aggregated metrics.
   - Cross-validation: time-series split (walk-forward).
   - Error analysis: peak vs off-peak performance.

5. **Deployment**
   - Save model artifact and preprocessing pipeline (joblib).
   - Expose as REST endpoint (FastAPI) for hourly predictions.
   - Scheduler (Airflow/Cron) to run hourly predictions.

## Synchronization & Integration
- Use timezone-aware timestamps; convert all sources to common timezone (e.g., local time).
- Join by nearest hour; for weather with different granularity, upsample or aggregate.
- Use unique `junction_id` keys and maintain metadata table with GPS coordinates.

