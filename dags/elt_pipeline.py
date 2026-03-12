from datetime import datetime, timedelta
import pandas as pd
from sqlalchemy import create_engine
import os

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from airflow.utils.dates import days_ago

# Default settings applied to all tasks
default_args = {
    'owner': 'data-eng',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

# The root directory inside the Docker container
DBT_DIR = "/opt/airflow/dbt_warehouse"
DATA_DIR = "/opt/airflow/data"

DB_URI = "postgresql+psycopg2://postgres:postgres@postgres:5432/warehouse"

def load_csv_to_postgres():
    """Extract CSV data and load into Postgres Raw schema."""
    engine = create_engine(DB_URI)
    
    print("Loading raw_users.csv...")
    users_df = pd.read_csv(f"{DATA_DIR}/raw_users.csv")
    users_df['created_at'] = pd.to_datetime(users_df['created_at'])
    users_df.to_sql('users', engine, schema='raw', if_exists='replace', index=False)
    
    print("Loading raw_orders.csv...")
    orders_df = pd.read_csv(f"{DATA_DIR}/raw_orders.csv")
    orders_df['created_at'] = pd.to_datetime(orders_df['created_at'])
    orders_df.to_sql('orders', engine, schema='raw', if_exists='replace', index=False)
    
    print("Data load complete.")

with DAG(
    'elt_pipeline_dbt',
    default_args=default_args,
    description='Orchestrates raw data ingestion, dbt transformations, and data quality testing.',
    schedule_interval=timedelta(days=1),
    start_date=days_ago(1),
    catchup=False,
    tags=['elt', 'dbt', 'postgres'],
) as dag:

    # Task 1: Load raw data via Python (Extract & Load)
    ingest_raw_data = PythonOperator(
        task_id='ingest_raw_data',
        python_callable=load_csv_to_postgres,
    )

    # Task 2: Run dbt dependencies (ensure dbt is ready)
    dbt_deps = BashOperator(
        task_id='dbt_deps',
        bash_command=f"cd {DBT_DIR} && dbt deps --profiles-dir .",
    )

    # Task 3: Run dbt transformations (Transform)
    dbt_run = BashOperator(
        task_id='dbt_run_models',
        bash_command=f"cd {DBT_DIR} && dbt run --profiles-dir .",
    )

    # Task 4: Run dbt tests (Data Quality Checks)
    # If this fails, the downstream tasks (e.g. publish to BI tool) will not execute.
    dbt_test = BashOperator(
        task_id='dbt_test_quality',
        bash_command=f"cd {DBT_DIR} && dbt test --profiles-dir .",
    )

    # Define the DAG dependency chain
    ingest_raw_data >> dbt_deps >> dbt_run >> dbt_test

# TODO: Add more robust error handling here
