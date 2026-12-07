# Model files

This directory is reserved for model documentation. **No weights or datasets
are included.**

When selecting a model:

1. Record its source, version, license, and intended use.
2. Verify that it is appropriate for the construction-site environment and
   obtain any required permissions.
3. Store downloaded weights outside the repository or under the ignored
   `models/weights/` directory.
4. Set the relevant path in `configs/models.toml`; never commit credentials or
   private training data.
5. Evaluate and document model performance on a properly authorized,
   representative dataset before operational use.

The configured YOLO family is only a placeholder. No detector, recognition
model, or trained PPE model is supplied here.
