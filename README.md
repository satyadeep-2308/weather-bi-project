# Weather BI Pipeline — MADSC301 Final Assessment

## Business Case
A European travel agency needs to monitor and analyze real-time and forecast weather
across major destinations (Paris, London, Berlin, Rome, Munich) to optimize trip
recommendations and marketing campaigns based on seasonal weather patterns.

## Pipeline Architecture
OpenWeatherMap API → Python/Jupyter → PostgreSQL → Apache Airflow → Power BI
## Tech Stack
| Layer | Tool |
|---|---|
| Data Collection | OpenWeatherMap API + Python requests |
| Data Cleaning | Pandas, NumPy |
| Data Storage | PostgreSQL |
| Orchestration | Apache Airflow 3.0 (daily @ 02:00) |
| Visualization | Matplotlib + Power BI |

## Project Structure
weather-bi-project/

├── dags/

│   └── weather_etl_dag.py       # Airflow DAG — daily schedule

├── notebooks/

│   ├── 01_extract.ipynb         # Fetch current weather + forecast from API

│   ├── 02_transform.ipynb       # Clean, normalize, add derived columns

│   ├── 03_load.ipynb            # Load cleaned data into PostgreSQL

│   └── 04_analysis.ipynb        # Analysis + 5 Matplotlib charts

├── data/

│   ├── raw/                     # Raw API responses (CSV)

│   └── processed/               # Cleaned parquet files + chart images

├── .env.example                 # Environment variable template

├── requirements.txt             # Python dependencies

└── README.md
## Setup Instructions

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/weather-bi-project.git
cd weather-bi-project
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment
```bash
cp .env.example .env
# Edit .env — add your OpenWeatherMap API key and PostgreSQL URL
```

### 4. Set up PostgreSQL
Create database and tables:
```sql
CREATE DATABASE weather_bi;
\c weather_bi

CREATE TABLE current_weather (
    id SERIAL PRIMARY KEY,
    city TEXT, country TEXT,
    temp_c NUMERIC(5,2), feels_like_c NUMERIC(5,2),
    humidity_pct INTEGER, wind_speed_ms NUMERIC(6,2),
    weather_main TEXT, weather_desc TEXT,
    recorded_at TIMESTAMP WITH TIME ZONE,
    ingested_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE weather_forecast (
    id SERIAL PRIMARY KEY,
    city TEXT, forecast_dt TIMESTAMP,
    temp_c NUMERIC(5,2), temp_min_c NUMERIC(5,2), temp_max_c NUMERIC(5,2),
    humidity_pct INTEGER, wind_speed_ms NUMERIC(6,2),
    weather_main TEXT, weather_desc TEXT,
    pop NUMERIC(4,2), temp_range_c NUMERIC(5,2),
    ingested_at TIMESTAMP DEFAULT NOW()
);
```

### 5. Run notebooks in order
```bash
jupyter notebook
```
Run: `01_extract` → `02_transform` → `03_load` → `04_analysis`

### 6. Start Airflow
```bash
export AIRFLOW_HOME=~/airflow
airflow standalone
```
Open http://localhost:8080 — trigger `weather_etl_pipeline`

## Cities Tracked
Paris, London, Berlin, Rome, Munich

## Data Sources
- Current Weather: `/data/2.5/weather` — real-time conditions
- 5-Day Forecast: `/data/2.5/forecast` — 3-hour interval predictions

## Key Insights
- Paris is currently the hottest city (29.46°C)
- Munich has the highest humidity (98%) and rain probability (20%)
- Rome has the lowest rain risk over 5 days (1.2%)
- Pipeline runs daily at 02:00 AM and takes ~20 seconds end-to-end

## Author
MADSC301 — Business Intelligence
EU Business School Munich — Term 3 AY 2025/26
