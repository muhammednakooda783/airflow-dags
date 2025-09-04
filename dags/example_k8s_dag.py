from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="example_k8s_dag",
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
    tags=["local-k8s"],
) as dag:
    say_hi = BashOperator(
        task_id="say_hi",
        bash_command="echo 'hello from a Kubernetes pod' && uname -a && sleep 5"
    )
