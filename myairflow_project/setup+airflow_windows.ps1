Write-Host "Setting up Airflow env for Windows..." -ForegroundColor Cyan

$env:AIRFLOW_HOME = (Get-Location).Path



$env:AIRFLOW__CORE__DAGS_FOLDER = "$env:AIRFLOW_HOME\dags"
$env:AIRFLOW__CORE__LOAD_EXAMPLES = "False"
$env:AIRFLOW__CORE__DAGS_FOLDER = "$env:AIRFLOW_HOME\dags"
$env:AIRFLOW__CORE__DAGS_FOLDER = "$env:AIRFLOW_HOME\dags"
$env:AIRFLOW__CORE__DAGS_FOLDER = "$env:AIRFLOW_HOME\dags"
