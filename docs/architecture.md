# Architecture notes

## Component boundaries

Each package under `src/` exposes an interface rather than a model-specific
implementation. Shared values such as frames, detections, tracked workers,
positions, and zone events are defined in `src/domain/models.py`. New adapters
should implement the corresponding protocol and keep model/runtime details
inside their component.

The planned flow is one frame per camera through detection, tracking,
recognition, positioning, and zone evaluation. Camera identity and capture time
travel with each frame so a future pipeline can preserve camera-local track
state and correlate emitted events. Cross-camera identity association is not
implemented.

## Configuration and errors

Camera, model, and system options are kept in separate TOML files in `configs/`.
`src/configuration.py` validates that each required file can be read and parsed
and raises `ConfigurationError` with the affected path if not. Keep secrets
outside checked-in configuration files.

Applications should use the standard `logging` module for diagnostics and
handle camera, model-loading, and inference failures at the component boundary.
Retries, alert delivery, persistence, and runtime orchestration remain future
work.

## Implementation sequence

1. Implement and test a PPE/person detector against an approved model and
   documented dataset.
2. Add stream lifecycle and reconnection handling for authorized cameras.
3. Implement tracking, positioning, and zone geometry with unit tests.
4. Integrate the existing face-recognition component only after confirming its
   interface, consent, and privacy requirements.
5. Add pipeline orchestration, event handling, and end-to-end tests.

No datasets, model weights, or performance claims are supplied by this
foundation.
