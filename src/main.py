"""Minimal entry point for checking the starter configuration."""

import argparse
import logging
from pathlib import Path

from src.configuration import ConfigurationError, load_config


def main() -> int:
    """Load configuration and report the current non-operational status."""
    parser = argparse.ArgumentParser(description="SafeSite AI starter")
    default_config_dir = Path(__file__).resolve().parent.parent / "configs"
    parser.add_argument(
        "--config-dir",
        type=Path,
        default=default_config_dir,
        help="directory containing cameras.toml, models.toml, and system.toml",
    )
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )
    logger = logging.getLogger("safesite")

    try:
        config = load_config(args.config_dir)
    except ConfigurationError:
        logger.exception("Configuration could not be loaded")
        return 1

    level = str(config.system.get("logging", {}).get("level", "INFO")).upper()
    logger.setLevel(level)
    logger.info("Configuration loaded from %s", args.config_dir)
    logger.info(
        "Starter interfaces are ready; camera capture and AI inference are not implemented"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
