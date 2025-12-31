from config import config

def test_config():
    # Basic access
    print("Env:", config.environment)
    print("debug mode:", config.debug)

    # Nested access
    print("task retries: ", config.task_defaults.retries)
    print("task retry delay: ", config.task_defaults.retry_delay_seconds)

    # Airflow settings
    print("Airflow executor: ", config.airflow.executor)
    print("Airflow parallelism: ", config.airflow.parallelism)

    # App info
    print("App name: ", config.app.name)
    print("App version: ", config.app.version)
    print("App owner: ", config.app.owner)

    # Using .get method
    print("Get Airflow executor (existing):", config.get("airflow.executor"))
    print("Get missing value (with default):", config.get("nonexistent.value", default="DEFAULT_VALUE"))

    # Show full config
    print("Full Config:", config.to_dict())

if __name__ == "__main__":
    test_config()
