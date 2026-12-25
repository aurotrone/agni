from __future__ import annotations

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

AGNI_CLI_CONFIG_DIR: Path = Path.home().resolve().joinpath(".config").joinpath("ag")


class AgniCliSettings(BaseSettings):
    config_file_path: Path = AGNI_CLI_CONFIG_DIR.joinpath("config.json")

    model_config = SettingsConfigDict(env_prefix="AGNI_")


agni_cli_settings = AgniCliSettings()
