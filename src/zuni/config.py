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

    def get_auth(
        self,
        key: str,
    ) -> Auth:
        """
        This check and loads the AUTH_FILE
        """
        self._check_config_dir()
        # This is for AUTH_FILE checking
        if not AUTH_FILE.exists():
            raise ConfigError(
                f"The {AUTH_FILE} dont exists.\nTry: zuni config or create it manually!"
            )

        # this opens AUTH_FILE
        with AUTH_FILE.open(mode="r", encoding="utf-8") as file:
            auth = json.load(file)
        try:
            return Auth(
                api_key=auth["API_KEY"], base_url=auth["BASE_URL"], model=auth["MODEL"]
            )
        except KeyError:
            raise ConfigError(f"{key} not found neither in enviroment or {AUTH_FILE}.")

    def _get_values(
        self,
        env_value: str,
    ) -> str | None:
        """
        This is the main logic of getting auth values in order
        env > AUTH_FILE

        args:
            env_value: This the  key_value that the fucntions checks for.
        """
        key = os.getenv(env_value)
        if key:
            return key
        kv = env_value.strip("ZUNI_")
        print(kv)
        auth = self.get_auth(key=kv)
        if kv == "API_KEY":
            key = auth.api_key
        elif kv == "BASE_URL":
            key = auth.base_url
        elif kv == "MODEL":
            key = auth.model

        return key

    def auth(self):
        api_key = self._get_values(env_value="ZUNI_API_KEY")
        base_url = self._get_values(env_value="ZUNI_BASE_URL")
        model = self._get_values(env_value="ZUNI_MODEL")

        return Auth(api_key=api_key, base_url=base_url, model=model)
