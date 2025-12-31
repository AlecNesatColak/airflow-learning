from datetime import datetime, timedelta
from airflow import DAG
from airflow.configuration import conf
from airflow.operators.python import PythonOperator

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from config import config


def print_hello():
    print("Hello Airflow")
    return "Hello success"

def print_date():
    print(f"Current date and time: ", datetime.now())


default_args = {
    'owner': config.app.owner,
    'retries': config.task_defaults.retries,
    'retry_delay': timedelta(seconds=config.task_defaults.retry_delay_seconds),
    'email_on_failure': config.task_defaults.email_on_failure,
    'depends_on_past': config.task_defaults.depends_on_past
}

dag = DAG(
    dag_id='hello_world_dag',
    default_args=default_args,
    description='My first Airflow DAG',
    schedule_interval='@daily',
    start_date=datetime(2025, 12, 31),
    catchup=False,
    tags=['practice', 'hello_world']
    )


task_hello = PythonOperator(
    task_id='print_hello',
    python_callable=print_hello,
    dag=dag
)

task_print_date = PythonOperator(
    task_id='print_date',
    python_callable=print_date,
    dag=dag
)

task_hello >> task_print_date