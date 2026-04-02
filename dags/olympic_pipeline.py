from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime, timedelta
import os

AIRFLOW_HOME = os.getenv('AIRFLOW_HOME', '/usr/local/airflow')
DBT_PROJECT_DIR = f"{AIRFLOW_HOME}/include/olympic_models"
DBT_FLAGS = f"--project-dir {DBT_PROJECT_DIR} --profiles-dir {DBT_PROJECT_DIR} --no-partial-parse"

default_args = {
    'owner': 'mahmoud_ehab',
    'retries': 1,
    'retry_delay': timedelta(minutes=2),
}

with DAG(
    dag_id='olympic_data_pipeline',
    default_args=default_args,
    start_date=datetime(2026, 3, 29),
    schedule=None,
    catchup=False,
    tags=['olympics', 'dbt', 'duckdb'],
) as dag:

    extract_data = BashOperator(
        task_id='extract_olympic_data',
        bash_command=f'python {AIRFLOW_HOME}/include/scripts/scraper.py'
    )

    load_seed = BashOperator(
        task_id='load_csv_to_db',
        bash_command=f'dbt seed {DBT_FLAGS}'
    )

    run_models = BashOperator(
        task_id='run_dbt_models',
        bash_command=f'dbt run {DBT_FLAGS}'
    )

    test_models = BashOperator(
        task_id='test_dbt_models',
        bash_command=f'dbt test {DBT_FLAGS}'
    )
 


    extract_data >> load_seed >> run_models >> test_models