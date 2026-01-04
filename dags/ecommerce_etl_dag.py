import sys
import os

PROJECT_ROOT = "/home/atul/ecom-data-engineering"
sys.path.insert(0, PROJECT_ROOT)


from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

from src.data_ingestion.load_staging import load_to_staging
from src.data_cleaning.staging_to_raw import staging_to_raw
from src.feature_engineering.build_dwh import build_dwh
from src.evaluation.data_quality_checks import data_quality_checks

default_args = {
    "owner": "atul",
    "retries": 1
}

with DAG(
    dag_id="ecommerce_etl_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    default_args=default_args
) as dag:

    ingest = PythonOperator(
        task_id="load_staging",
        python_callable=load_to_staging
    )

    transform = PythonOperator(
        task_id="staging_to_raw",
        python_callable=staging_to_raw
    )

    dwh_load = PythonOperator(
        task_id="build_dwh",
        python_callable=build_dwh
    )

    quality = PythonOperator(
        task_id="data_quality_checks",
        python_callable=data_quality_checks
    )

    ingest >> transform >> dwh_load >> quality
