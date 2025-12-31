# My Airflow Project

## Project Overview

This project demonstrates an extensible configuration system for an Apache Airflow project, supporting multiple environments (local, production, etc.), config overrides via environment variables, and modern Python project setup using pipenv.

---

## Getting Started

### 1. Clone the Repo

```bash
git clone <your-repo-url>
cd learning-airflow
```

---

### 2. Python Environment & Dependencies

This project uses `pipenv` for dependency and virtual environment management, as specified by `Pipfile`.

**To create and activate a virtual environment:**

```bash
pip install pipenv         # (if Pipenv is not already installed)
cd myairflow_project
pipenv install             # Installs all dependencies from Pipfile
pipenv shell               # Activates the virtual environment
```

---

### 3. Configuration System

#### Configuration Location

Main config files are:
- `configs/base.yaml`: default settings for all environments.
- `configs/production.yaml`: production-specific overrides.

#### Config Structure Example (`base.yaml`):

```yaml
environment: local
debug: true

airflow:
  executor: LocalExecutor
  parallelism: 32

task_defaults:
  retries: 2
  retry_delay_seconds: 30

# ... more settings ...
```

#### Environment-Specific Override Example (`production.yaml`):

```yaml
environment: production
debug: false

airflow:
  executor: KubernetesExecutor
  parallelism: 120
```
All config values in `production.yaml` override values in `base.yaml` when the environment is set to `production`.

---

### 4. Selecting Environment

**Set the environment by exporting the `ENVIRONMENT` variable before running code:**

```powershell
$env:ENVIRONMENT="production"; python myairflow_project/testconfig.py
```
or in bash:
```bash
ENVIRONMENT=production python myairflow_project/testconfig.py
```

- The loader then merges `base.yaml` and `production.yaml` settings.
- The config loader also reflects the current environment in the config output **if it's set in the environment YAML** (`environment: production`).

---

### 5. Overriding Config Values with Environment Variables

You can override any config value from the OS environment, without changing the YAML, using the `CONFIG__` prefix and double underscores for nesting.

**Example:**  
To override the Airflow parallelism and logging level:

```powershell
$env:CONFIG__AIRFLOW__PARALLELISM="200"
$env:CONFIG__LOGGING__LEVEL="DEBUG"
python myairflow_project/testconfig.py
```

**General Rule:**  
`CONFIG__SECTION__KEY=VALUE` (case-insensitive; keys are lowercased in Python)

---

### 6. Running Tests

A sample test script, `testconfig.py`, shows how to access config values and demonstrates overrides:

```python
from config import config

def test_config():
    print("Env:", config.environment)
    print("debug mode:", config.debug)
    print("Airflow executor: ", config.airflow.executor)
    print("Get missing value (with default):", config.get("nonexistent.value", default="DEFAULT_VALUE"))
    print("Full Config:", config.to_dict())

if __name__ == "__main__":
    test_config()
```

**Run:**
```bash
python myairflow_project/testconfig.py
```

---

## Other Useful Info

- **Logger Output:** The logger in `config.py` uses the module name and reflects the default log level (`WARNING` unless set otherwise in the config).
- **Formatting:** Use built-in scripts in your `Pipfile`—for example, to auto-format code:
  ```bash
  pipenv run format
  ```

---

## Troubleshooting

- Make sure to set environment variables **in the same shell or command** where Python runs.
- If config values don’t seem to change, confirm that `production.yaml` is being loaded and that environment overrides are applied as documented.

---

Let me know if you want extra sections, such as writing/using Airflow DAGs or testing best practices for this setup!
