# Traffic Volumes

## Project overview
Forecast hourly traffic volumes at road junctions using historical traffic sensor data. This repository contains EDA, preprocessing, feature engineering, model training, and evaluation notebooks and helper modules to reproduce results.

## Repository structure
```
traffic-prediction/
├── data/
│   ├── raw/                # raw CSVs / sensor exports (do NOT push sensitive raw data)
│   ├── processed/          # aggregated hourly CSVs used by notebooks
│   └── README.md           # dataset description & licensing
├── notebooks/
│   ├── 01_EDA_and_preproc.ipynb
│   └── 02_modeling_and_eval.ipynb
├── src/
│   ├── data_processing.py  # reusable functions: load, aggregate, impute, save
│   ├── features.py         # feature engineering functions
│   └── models.py           # model training / inference utilities
├── requirements.txt
├── environment.yml         # optional conda env
├── README.md
└── presentation/           # slides (PDF / PPTX)
```

## Quick start
1. Clone the repo:
```bash
git clone https://github.com/Karthikn1994/traffic-prediction.git
cd traffic-prediction
```

2. Create a virtual environment and install dependencies:
```bash
python -m venv venv
source venv/bin/activate   # mac/linux
venv\Scripts\activate    # windows
pip install -r requirements.txt
```

3. Place your raw sensor CSV files in `data/raw/`. Expected minimal columns:
- `timestamp` (ISO datetime)
- `junction_id` or `sensor_id`
- `vehicle_count` (numeric)

4. Run the EDA & preprocessing notebook:
`notebooks/01_EDA_and_preproc.ipynb`

## Data guidance
- Keep raw data out of the repository if it contains sensitive info. Use `data/raw/` for local files and add it to `.gitignore`.
- Provide a `data/README.md` describing column names, timezone, sampling frequency, and any event calendars used.

## Reproducing results
1. Run `notebooks/01_EDA_and_preproc.ipynb` to produce `data/processed/hourly_aggregated.csv` and `data/processed/hourly_model_ready.csv`.
2. Run `notebooks/02_modeling_and_eval.ipynb` to train models and generate evaluation metrics and predictions.

## Presentation
A short slide deck is included in `presentation/` summarizing EDA, feature engineering, models, and recommendations.


