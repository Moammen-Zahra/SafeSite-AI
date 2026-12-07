# SafeSite AI

SafeSite AI is a graduation project foundation for real-time construction-site
safety monitoring from multiple CCTV streams. Its planned computer-vision
pipeline covers personal protective equipment (PPE), worker tracking and
positioning, restricted zones, and worker identification.

> **Development foundation only:** this repository contains configuration
> templates and component interfaces, not an operational monitoring system.
> No model weights, datasets, or evaluation results are included. Do not rely
> on this starter project for live safety decisions.

## Project status

| Component | Status |
| --- | --- |
| PPE detection | In progress; interface only in this repository |
| Face recognition | Reported complete by the project; implementation was not present in the starter repository |
| Person tracking | Not started; interface only |
| Worker position estimation | Not started; interface only |
| Restricted-zone monitoring | Not started; interface only |
| Unified real-time pipeline | Not started; interface only |
| Multiple camera streams | Configuration and stream interfaces only |

## Architecture

```text
CCTV sources
    ↓
src/video/          camera and frame contracts
    ↓
src/detection/      PPE/person detections
    ↓
src/tracking/       persistent worker IDs
    ↓
src/recognition/    optional worker identity
    ↓
src/positioning/    image/site positions
    ↓
src/zones/          restricted-zone events
    ↓
src/integration/    future pipeline orchestration
```

Shared frame and result types live in `src/domain/`. Each component currently
defines a Python `Protocol` so implementations can be added or replaced
without coupling the other modules to a specific model or tracking library.
`src/configuration.py` loads the separate TOML templates in `configs/`.
See [the architecture notes](docs/architecture.md) for extension guidance.

## Requirements

- Python 3.11 or newer
- OpenCV for video processing
- PyTorch for deep-learning runtimes
- Ultralytics for YOLOv8/YOLO11 model integration

Install the Python dependencies in a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

PyTorch installation can vary by operating system and CPU/GPU/CUDA setup. If
the default package is unsuitable for your hardware, use the official PyTorch
installation selector and follow its instructions.

## Configuration

Edit these files before adding implementations:

- `configs/cameras.toml` — camera IDs, source addresses/device indices, and
  enabled state. Keep credentials out of version control; use environment
  variables or a secret manager for authenticated camera URLs.
- `configs/models.toml` — model family and local weight paths. Paths are
  placeholders; no model files are provided.
- `configs/system.toml` — logging level and general runtime settings.

The starter camera entry is disabled and has no network address. Do not enable
a camera until a stream implementation and suitable access controls are in
place.

## Run and validate

From the repository root, validate/load the configuration and print the
starter status:

```bash
python -m src.main
```

This command does **not** open cameras or run inference. To load configuration
from another directory:

```bash
python -m src.main --config-dir path/to/configs
python -m scripts.validate_config --config-dir path/to/configs
```

The second command validates configuration without starting the application.

Run the interface/configuration tests with the Python standard library:

```bash
python -m unittest discover -s tests -v
```

## Repository layout

```text
configs/                 Separate camera, model, and system templates
docs/                    Architecture and implementation notes
models/                  Model acquisition guidance; no weights
scripts/                 Local utility scripts
src/
  detection/              PPE/person detector interface
  domain/                 Shared frame and result data types
  integration/            Pipeline orchestration interface
  positioning/            Worker position interface
  recognition/            Face/worker identification interface
  tracking/               Worker tracking interface
  video/                  Camera and frame-source interfaces
  zones/                  Restricted-zone interface
tests/                    Starter interface/configuration tests
```

## Safety and privacy

Treat camera streams, face data, worker identities, and location records as
sensitive data. Obtain the necessary permissions, define retention and access
policies, and assess local privacy and workplace regulations before collecting
or processing footage. This project is not a substitute for site safety
procedures or qualified human oversight.
