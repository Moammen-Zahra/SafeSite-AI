"""Loading and validation for the separate TOML configuration files."""

from dataclasses import dataclass
import logging
from pathlib import Path
import tomllib
from typing import Any


class ConfigurationError(ValueError):
    """Raised when a required configuration file cannot be loaded."""


@dataclass(frozen=True)
class AppConfig:
    """Configuration sections loaded from the project TOML files."""

    cameras: dict[str, Any]
    models: dict[str, Any]
    system: dict[str, Any]


def load_config(config_dir: str | Path) -> AppConfig:
    """Load camera, model, and system TOML configuration from a directory."""
    directory = Path(config_dir)
    sections: dict[str, dict[str, Any]] = {}

    for name in ("cameras", "models", "system"):
        path = directory / f"{name}.toml"
        try:
            with path.open("rb") as config_file:
                sections[name] = tomllib.load(config_file)
        except (OSError, tomllib.TOMLDecodeError) as error:
            raise ConfigurationError(f"Unable to load {path}: {error}") from error

    logging_config = sections["system"].get("logging", {})
    if not isinstance(logging_config, dict):
        raise ConfigurationError(f"Invalid logging section in {directory / 'system.toml'}")
    level = logging_config.get("level", "INFO")
    if not isinstance(level, str) or level.upper() not in logging.getLevelNamesMapping():
        raise ConfigurationError(
            f"Invalid logging level in {directory / 'system.toml'}: {level!r}"
        )

    return AppConfig(**sections)
