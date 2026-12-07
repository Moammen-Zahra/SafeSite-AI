"""Tests for starter configuration loading and shared result validation."""

from pathlib import Path
import tempfile
import unittest

from src.configuration import ConfigurationError, load_config
from src.domain.models import Detection


ROOT = Path(__file__).resolve().parents[1]


class ConfigurationTests(unittest.TestCase):
    def test_loads_repository_templates(self) -> None:
        config = load_config(ROOT / "configs")

        self.assertIn("site_gate", config.cameras["cameras"])
        self.assertEqual(config.models["ppe"]["weights"], "")
        self.assertEqual(config.system["logging"]["level"], "INFO")

    def test_reports_missing_file(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ConfigurationError, "cameras.toml"):
                load_config(directory)

    def test_rejects_malformed_toml(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            config_dir = Path(directory)
            (config_dir / "cameras.toml").write_text("[cameras\n", encoding="utf-8")
            (config_dir / "models.toml").write_text("", encoding="utf-8")
            (config_dir / "system.toml").write_text("", encoding="utf-8")

            with self.assertRaisesRegex(ConfigurationError, "cameras.toml"):
                load_config(config_dir)

    def test_rejects_unknown_logging_level(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            config_dir = Path(directory)
            (config_dir / "cameras.toml").write_text("", encoding="utf-8")
            (config_dir / "models.toml").write_text("", encoding="utf-8")
            (config_dir / "system.toml").write_text(
                '[logging]\nlevel = "VERBOSE"\n', encoding="utf-8"
            )

            with self.assertRaisesRegex(ConfigurationError, "logging level"):
                load_config(config_dir)


class DetectionTests(unittest.TestCase):
    def test_rejects_invalid_confidence(self) -> None:
        with self.assertRaisesRegex(ValueError, "confidence"):
            Detection((0, 0, 10, 10), "helmet", 1.1)

    def test_rejects_unordered_box(self) -> None:
        with self.assertRaisesRegex(ValueError, "bounding_box"):
            Detection((10, 0, 5, 10), "helmet", 0.9)


if __name__ == "__main__":
    unittest.main()
