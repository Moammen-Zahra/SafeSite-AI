"""Tests for starter configuration loading and shared result validation."""

from pathlib import Path
import shutil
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
            for name in ("cameras", "models"):
                shutil.copy(ROOT / "configs" / f"{name}.toml", config_dir)
            (config_dir / "system.toml").write_text(
                '[logging]\nlevel = "VERBOSE"\n\n[runtime]\nmax_cameras = 4\n',
                encoding="utf-8",
            )

            with self.assertRaisesRegex(ConfigurationError, "logging level"):
                load_config(config_dir)

    def test_requires_camera_section(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            config_dir = Path(directory)
            for name in ("cameras", "models", "system"):
                (config_dir / f"{name}.toml").write_text("", encoding="utf-8")

            with self.assertRaisesRegex(ConfigurationError, "cameras.toml"):
                load_config(config_dir)

    def test_rejects_invalid_camera_source(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            config_dir = Path(directory)
            (config_dir / "cameras.toml").write_text(
                "[cameras.site_gate]\nsource = -1\nenabled = false\n",
                encoding="utf-8",
            )
            shutil.copy(ROOT / "configs/models.toml", config_dir)
            shutil.copy(ROOT / "configs/system.toml", config_dir)

            with self.assertRaisesRegex(ConfigurationError, "source"):
                load_config(config_dir)

    def test_requires_model_sections(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            config_dir = Path(directory)
            for name in ("cameras", "system"):
                shutil.copy(ROOT / "configs" / f"{name}.toml", config_dir)
            (config_dir / "models.toml").write_text("", encoding="utf-8")

            with self.assertRaisesRegex(ConfigurationError, "Model section"):
                load_config(config_dir)


class DetectionTests(unittest.TestCase):
    def test_rejects_invalid_confidence(self) -> None:
        with self.assertRaisesRegex(ValueError, "confidence"):
            Detection((0, 0, 10, 10), "helmet", 1.1)

    def test_rejects_unordered_box(self) -> None:
        with self.assertRaisesRegex(ValueError, "bounding_box"):
            Detection((10, 0, 5, 10), "helmet", 0.9)

    def test_rejects_non_finite_coordinates(self) -> None:
        with self.assertRaisesRegex(ValueError, "finite"):
            Detection((0, 0, float("nan"), 10), "helmet", 0.9)

    def test_rejects_zero_area_box(self) -> None:
        with self.assertRaisesRegex(ValueError, "positive width"):
            Detection((0, 0, 0, 10), "helmet", 0.9)

    def test_rejects_non_finite_confidence(self) -> None:
        with self.assertRaisesRegex(ValueError, "confidence"):
            Detection((0, 0, 10, 10), "helmet", float("inf"))


if __name__ == "__main__":
    unittest.main()
