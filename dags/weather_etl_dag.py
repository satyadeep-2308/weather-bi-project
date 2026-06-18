from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import subprocess
import os

PROJECT_PATH   = "/Users/satyadeeppanga/Downloads/weather-bi-project"
NOTEBOOKS_PATH = os.path.join(PROJECT_PATH, "notebooks")

def run_notebook(notebook_name):
    notebook_path = os.path.join(NOTEBOOKS_PATH, f"{notebook_name}.ipynb")
    result = subprocess.run([
        "/opt/anaconda3/bin/jupyter", "nbconvert",
        "--to", "notebook",
        "--execute",
        "--inplace",
        "--ExecutePreprocessor.timeout=120",
        "--ExecutePreprocessor.kernel_name=python3",
        notebook_path
    ], capture_output=True, text=True,
       env={**os.environ, "PATH": "/opt/anaconda3/bin:/usr/local/bin:/usr/bin:/bin"}
    )

    if result.returncode != 0:
        raise Exception(f"Notebook {notebook_name} failed:\n{result.stderr}")
    print(f"✅ {notebook_name} executed successfully")

default_args = {
    "owner": "airflow",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="weather_etl_pipeline",
    default_args=default_args,
    description="Daily ETL pipeline for European city weather data",
    start_date=datetime(2026, 6, 17),
    schedule="@daily",
    catchup=False,
    tags=["weather", "etl", "bi"],
) as dag:

    extract = PythonOperator(
        task_id="extract",
        python_callable=lambda: run_notebook("01_extract")
    )
    transform = PythonOperator(
        task_id="transform",
        python_callable=lambda: run_notebook("02_transform")
    )
    load = PythonOperator(
        task_id="load",
        python_callable=lambda: run_notebook("03_load")
    )
    analyse = PythonOperator(
        task_id="analyse",
        python_callable=lambda: run_notebook("04_analysis")
    )

    extract >> transform >> load >> analyse
