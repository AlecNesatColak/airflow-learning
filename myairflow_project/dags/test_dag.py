import sys
from pathlib import Path
import trace

sys.path.insert(0, str(Path(__file__).parent.parent))

def test_dag_loading():

    try:
        from dags import hello_world_dag

        dag = hello_world_dag.dag

        print("DAG loaded: ", dag.dag_id)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_dag_loading()

