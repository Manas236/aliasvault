import os
import pathlib
from typing import Final

# Project constants
APP_NAME: Final[str] = "aliasvault"
DEFAULT_CONFIG_DIR: Final[pathlib.Path] = pathlib.Path.home() / f".{APP_NAME}"
VAULT_FILE: Final[pathlib.Path] = DEFAULT_CONFIG_DIR / "vault.enc"
CONFIG_FILE: Final[pathlib.Path] = DEFAULT_CONFIG_DIR / "config.yaml"

def ensure_config_dir() -> None:
    """
    Ensures the application configuration directory exists.
    """
    DEFAULT_CONFIG_DIR.mkdir(parents=True, exist_ok=True)

def get_vault_path() -> pathlib.Path:
    """
    Returns the absolute path to the encrypted vault file.
    """
    return VAULT_FILE

def get_config_path() -> pathlib.Path:
    """
    Returns the absolute path to the YAML configuration file.
    """
    return CONFIG_FILE

def is_vault_initialized() -> bool:
    """
    Checks if the encrypted vault already exists on disk.
    """
    return VAULT_FILE.exists()