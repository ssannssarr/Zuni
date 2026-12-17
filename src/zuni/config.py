"This files contains logic for Configurations"

import json
import os
from pathlib import Path

from zuni import Auth
from zuni.errors import ConfigError

CONFIG_DIR = Path.home() / ".config/zuni"
CONFIG_FILE = CONFIG_DIR / "config.json"  # This handles the basic configuration values
AUTH_FILE = CONFIG_DIR / "auth.json"  # This handles configuration related to API


class GetConfig:
    def _check_config_dir(self) -> None:
        """
        This checks for the CONFIG_DIR and create if dont exist
        """
        if not CONFIG_DIR.exists():
            CONFIG_DIR.mkdir(parents=True, exist_ok=True)

    def load_config(self):
        # TODO
        pass

    def _read_auth_file(self):
        if not AUTH_FILE.exists():
            return {}
        try:
            with AUTH_FILE.open("r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            raise ConfigError(f"The {AUTH_FILE} is malformed!!")

    def auth(self):
        file_val = self._read_auth_file()
        values = {
            name: os.getenv(f"ZUNI_{name}") or file_val.get(name)
            for name in ("API_KEY", "BASE_URL", "MODEL")
        }
        missing = [name for name, value in values.items() if not value]
        if missing:
            raise ConfigError(
                f"Missing {', '.join(missing)}. Set ZUNI_* environment variables "
                f"or add them to {AUTH_FILE}."
            )

        return Auth(
            api_key=values["API_KEY"],
            base_url=values["BASE_URL"],
            model=values["MODEL"],
        )
