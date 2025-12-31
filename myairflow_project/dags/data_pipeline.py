from datetime import datetime, timedelta
import re
from airflow import DAG
from airflow.configuration import conf
from airflow.operators.python import PythonOperator

import sys
from pathlib import Path

from myairflow_project.dags.hello_world_dag import default_args

sys.path.insert(0, str(Path(__file__).parent.parent))
from config import config


def extract():
    print("Extracts data")
    return "Extraction completed"

def validate():
    print("Validating data")
    return "Validation completed"

def transform():
    print("Transforming data")
    return "Transformation completed"

def load():
    print("Loading data")
    return "Load completed"

def email():
    print("Emailing data")
    return "Email completed"

def report():
    print("Reporting data")
    return "Report completed"


default_args = {
    'owner': config.app.owner,
    'retries': config.task_defaults.retries,
    'retry_delay': timedelta(seconds=config.task_defaults.retry_delay_seconds)
}


dag = DAG(
    dag_id='data_pipeline_dag',
    default_args=default_args,
    description='ETL pipeline',
    schedule_interval='@daily',
    start_date=timedelta(2025,12,31),
    catchup=False,
    tags=['etl', 'practice']
)

extract_task = PythonOperator(task_id='extract', python_callable=extract, dag=dag)
validate_task = PythonOperator(task_id='validate', python_callable=validate, dag=dag)
transform_task = PythonOperator(task_id='transform', python_callable=transform, dag=dag)
load_task = PythonOperator(task_id='load', python_callable=load, dag=dag)
email_task = PythonOperator(task_id='email', python_callable=email, dag=dag)
report_task = PythonOperator(task_id='report', python_callable=report, dag=dag)


extract_task >> [validate_task, transform_task] >> load_task >> [email_task, report_task]

