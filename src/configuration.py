"""Loading and validation for the separate TOML configuration files."""

from dataclasses import dataclass
import logging
import math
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

    camera_config = sections["cameras"].get("cameras")
    if not isinstance(camera_config, dict):
        raise ConfigurationError(
            f"Missing [cameras] section in {directory / 'cameras.toml'}"
        )
    for camera_id, camera in camera_config.items():
        if not isinstance(camera, dict):
            raise ConfigurationError(f"Invalid camera configuration: {camera_id}")
        source = camera.get("source")
        valid_source = (
            isinstance(source, str) and bool(source.strip())
        ) or (isinstance(source, int) and not isinstance(source, bool) and source >= 0)
        if not valid_source or not isinstance(camera.get("enabled"), bool):
            raise ConfigurationError(
                f"Camera {camera_id!r} requires a non-empty source and boolean enabled value"
            )

    model_config = sections["models"]
    for model_name in ("ppe", "person", "recognition"):
        model = model_config.get(model_name)
        if not isinstance(model, dict) or not isinstance(model.get("weights"), str):
            raise ConfigurationError(
                f"Model section [{model_name}] with a string weights path is required "
                f"in {directory / 'models.toml'}"
            )
        if model_name != "recognition":
            confidence = model.get("confidence_threshold")
            if (
                not isinstance(model.get("family"), str)
                or not model["family"].strip()
                or isinstance(confidence, bool)
                or not isinstance(confidence, (int, float))
                or not math.isfinite(confidence)
                or not 0.0 <= confidence <= 1.0
            ):
                raise ConfigurationError(
                    f"Model [{model_name}] requires a family and a confidence_threshold "
                    "between 0.0 and 1.0"
                )

    runtime_config = sections["system"].get("runtime")
    if (
        not isinstance(runtime_config, dict)
        or isinstance(runtime_config.get("max_cameras"), bool)
        or not isinstance(runtime_config.get("max_cameras"), int)
        or runtime_config["max_cameras"] < 1
    ):
        raise ConfigurationError(
            f"System configuration requires a positive integer max_cameras "
            f"in {directory / 'system.toml'}"
        )

    logging_config = sections["system"].get("logging")
    if not isinstance(logging_config, dict):
        raise ConfigurationError(
            f"Missing or invalid [logging] section in {directory / 'system.toml'}"
        )
    level = logging_config.get("level", "INFO")
    if not isinstance(level, str) or level.upper() not in logging.getLevelNamesMapping():
        raise ConfigurationError(
            f"Invalid logging level in {directory / 'system.toml'}: {level!r}"
        )

    return AppConfig(**sections)
