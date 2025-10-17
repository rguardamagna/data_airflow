from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime

def _extract_quotes():
    import requests
    import json

    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    quote=response.json()

    with open("/opt/airflow/dags/quotes.json", "w") as file:
        json.dump(quote, file, indent=4)
    
    print("citra extraida y guardada")

with DAG(
    dag_id="quotes_extraction_dag",
    start_date= datetime(2024, 1, 1),
    schedule_interval=None,
    catchup=False,
    tags=["quotes", "api_extraction"],
) as dag:
    start_task = BashOperator(
        task_id="start_task",
        bash_command='echo "Iniciando la extracción de citas"'
    )

    extract_quotes_task = PythonOperator(
        task_id="extract_quotes_task",
        python_callable=_extract_quotes
    )

    end_task = BashOperator(
        task_id="end_task",
        bash_command='echo "Extracción de citas completada"'
    )

    start_task >> extract_quotes_task >> end_task