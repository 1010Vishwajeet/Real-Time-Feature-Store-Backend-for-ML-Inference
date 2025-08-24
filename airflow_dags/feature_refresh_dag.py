
from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from datetime import datetime, timedelta
from service.feature_service import refresh_features

default_args = {
    'owner': 'ml_team',
    'depends_on_past': False,
    'email_on_failure': True,
    'email': ['ml-notify@example.com'],
    'retries': 1,
    'retry_delay': timedelta(minutes=10),
}

dag = DAG(
    'feature_refresh_dag',
    default_args=default_args,
    description='Daily DAG to refresh ML features in cache',
    schedule_interval=timedelta(days=1),
    start_date=datetime(2023, 1, 1),
    catchup=False,
)

def refresh_task():
    refresh_features()

refresh_op = PythonOperator(
    task_id='refresh_features',
    python_callable=refresh_task,
    dag=dag,
)
