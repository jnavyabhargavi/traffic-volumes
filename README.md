# Hourly Traffic Volume Forecasting Project

## Overview
This project develops a predictive model to forecast hourly traffic volumes at different road junctions using historical traffic, weather, and special-event data.  
Files included in this package:
- `traffic_forecast.ipynb` — Jupyter notebook with the full workflow (research, data collection, integration, EDA, modeling, evaluation, and deployment notes).
- `pipeline.py` — A command-line runnable Python script that executes the data pipeline and trains a model.
- `integrated_dataset_sample.csv` — A small synthetic integrated dataset (sample) to test the pipeline.
- `requirements.txt` and `environment.yml` — Python dependencies.
- `presentation.pptx` — Slide deck summarizing methodology and results.
- `design_document.md` — Detailed design and architecture.
- `traffic_forecast_project.zip` — This archive (downloadable).

## Research Report — Effect of Traffic on Uber's Business (brief)

**Key mechanisms by which traffic affects ride‑sharing fares and business:**
1. **Surge / Dynamic Pricing:** High congestion often increases demand (longer wait times, fewer available drivers nearby) and reduces supply efficiency, triggering surge multipliers that raise fares.
2. **Time-based charges & trip duration:** Congestion increases trip durations, which in time-based fare models increases total fares even if distance is unchanged.
3. **Driver behaviour & earnings:** Drivers may avoid congested areas or demand higher fares for trips into those areas. Increased per-trip times reduce trips/hour a driver can complete.
4. **Operational costs & customer experience:** More fuel consumption and longer idle times increase costs and degrade customer experience, impacting retention.
5. **Route choice and distance:** Congestion can cause re-routing that increases distance, also raising distance-based charges.
6. **Marketplace effects:** During large events or adverse weather, both demand and congestion rise; platforms must balance pricing, supply incentives, and customer satisfaction.

**Business implications & use-cases for forecasting:**
- Short-term forecasting of congestion enables dynamic driver incentives and smarter surge pricing with better fairness controls.
- Predictive models can improve ETAs, routing, and pricing transparency.
- Forecasts can reduce idle times and optimize driver rebalancing.

## How to use this package
1. Extract the ZIP and open `traffic_forecast.ipynb` in JupyterLab or Jupyter Notebook.
2. `pip install -r requirements.txt` or create the environment using `environment.yml`.
3. Run `python pipeline.py --input integrated_dataset_sample.csv --output model_output/` to execute the pipeline end-to-end (data processing -> train -> evaluate).
4. Replace the sample dataset with your real historical traffic CSV and run the notebook or script.

## Notes on data sourcing (weather & events)
This project provides ready-to-run code cells which fetch:
- **Weather** from public APIs (example: Open-Meteo or NOAA/Meteostat) using latitude/longitude.
- **Special events** from public event listings (Eventbrite API, municipal event pages) or calendar sources (Google Calendar exports) for the relevant dates.

By default the notebook uses a placeholder `location` variable. Update it to your city coordinates before running the data-collection cells.

