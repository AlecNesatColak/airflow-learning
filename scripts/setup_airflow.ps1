# Set AIRFLOW_HOME to the current directory
$env:AIRFLOW_HOME = (Get-Location).Path

# Set Airflow core configs
$env:AIRFLOW__CORE__DAGS_FOLDER = "$($env:AIRFLOW_HOME)\dags"
$env:AIRFLOW__CORE__LOAD_EXAMPLES = "False"
$env:AIRFLOW__CORE__EXECUTOR = "LocalExecutor"
$env:AIRFLOW__WEBSERVER__EXPOSE_CONFIG = "True"
# Set auth manager for Airflow 2.7.3 (use built-in FAB, not provider)
$env:AIRFLOW__CORE__AUTH_MANAGER = "airflow.auth.managers.fab.fab_auth_manager.FabAuthManager"

# Set Airflow DB connection (sqlite in AIRFLOW_HOME) - Windows needs 4 slashes and forward slashes
$dbPath = (Resolve-Path $env:AIRFLOW_HOME).Path + "\airflow.db"
$env:AIRFLOW__DATABASE__SQL_ALCHEMY_CONN = "sqlite:///" + ($dbPath -replace '\\', '/')
