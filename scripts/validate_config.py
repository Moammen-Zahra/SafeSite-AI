"""Validate the starter configuration without opening cameras or loading models."""

import argparse
from pathlib import Path

from src.configuration import ConfigurationError, load_config


def main() -> int:
    """Return a nonzero exit code when a configuration file is invalid."""
    parser = argparse.ArgumentParser(description=__doc__)
    default_config_dir = Path(__file__).resolve().parent.parent / "configs"
    parser.add_argument("--config-dir", type=Path, default=default_config_dir)
    args = parser.parse_args()

    try:
        load_config(args.config_dir)
    except ConfigurationError as error:
        parser.exit(1, f"{error}\n")

    print(f"Configuration is valid: {args.config_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
