

import os
from pathlib import Path
from typing import Any, Dict, Optional
import yaml
from logging import getLogger

LOGGER = getLogger(__name__)

print("Logger initialized: ", LOGGER)


class Config:

    def __init__(self):
        self._data = {}
        self._loaded = False

    def load_yaml(self, file_path: str, required: bool = True) -> None:

        path = Path(file_path)

        if not path.exists():
            if required:
                raise FileNotFoundError(f"Configuration file not found: {file_path}")
            else:
                LOGGER.warning(f"Optional Configuration file not found: {file_path}")
                return

        with open(path, 'r') as f:
            yaml_data = yaml.safe_load(f)

        if yaml_data:
            self._merge_dict(yaml_data)
            LOGGER.info(f"Configuration file loaded successfully: {file_path}")


    def _merge_dict(self, new_data: Dict[str, Any]) -> None:
        for key, value in new_data.items():
            if key in self._data and isinstance(self._data[key], dict) and isinstance(value, dict):
                self._merge_nested(self._data[key], value)
            else:
                self._data[key] = value

    def _merge_nested(self, existing: Dict, new: Dict) -> None:
        for key, value in new.items():
            if key in existing and isinstance(existing[key], dict) and isinstance(value, dict):
                self._merge_nested(existing[key], value)
            else:
                existing[key] = value

    def load_env_overrides(self) -> None:
        for env_key, env_value in os.environ.items():
            if env_key.startswith('CONFIG__'):
                parts = env_key[8:].lower().split('__')
                self._set_nested_value(parts, env_value)

    def _set_nested_value(self, keys: list, value: str) -> None:
        current = self.data
        for key in keys[:-1]:
            if key not in current:
                current[key] = {}
            current = current[key]

        current[keys[-1]] = self._convert_value(value)

    def _convert_value(self, value: str) -> Any:
        if value.lower() in ['true', 'yes', '1']:
            return True
        if value.lower() in ['false', 'no', '0']:
            return False
        
        try:
            return int(value)
        except ValueError:
            pass

        try:
            return float(value)
        except ValueError:
            pass

        return value

    def get(self, key: str, default: Any = None) -> Any:

        keys = key.split('.')
        current = self._data

        for k in keys:
            if isinstance(current, dict) and k in current:
                current = current[k]
            else:
                return default

            return current

    def __getattr__(self, name: str) -> Any:

        if name.startswith('_'):
            return object.__getattribute__(self, name)

        if name in self._data:
            value = self._data[name]

            if isinstance(value, dict):
                return ConfigSection(value)
            return value

        raise AttributeError(f"Attribute {name} not found in configuration")

    def to_dict(self) -> Dict[str, Any]:
        return self._data.copy()

class ConfigSection:

    def __init__(self, data: Dict[str, Any]):
        self._data = data

    def __getattr__(self, name: str) -> Any:
        if name.startswith('_'):
            return object.__getattribute__(self, name)

        if name in self._data:
            value = self._data[name]

            if isinstance(value, dict):
                return ConfigSection(value)
            return value

        raise AttributeError(f"Attribute {name} not found in configuration")

    def get(self, key: str, default: Any = None) -> Any:
        return self._data.get(key, default)


config = Config()

BASE_PATH = Path(__file__).parent
print("BASE_PATH :", BASE_PATH)

config.load_yaml(BASE_PATH / 'configs' / 'base.yaml', required=True)

environment = os.getenv('ENVIRONMENT', 'local')
print("ENV: ", os.getenv("ENVIRONMENT"))
env_config_path = BASE_PATH / 'configs' / f'{environment}.yaml'
config.load_yaml(env_config_path, required=False)

secret_config_path = BASE_PATH / 'configs' / 'secrets.yaml'
config.load_yaml(str(secret_config_path), required=False)

config.load_env_overrides()

LOGGER.info("Configuration loaded successfully for environment: %s", environment)