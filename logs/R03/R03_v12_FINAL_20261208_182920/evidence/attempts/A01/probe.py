
import numpy as np
from pathlib import Path
import load_evaluation_dataset as loader

sample = Path(
    "../../EvaluationDataset/Male0/"
    "training0/classe_0.dat"
)

raw = np.fromfile(
    sample, dtype=np.int16
).astype(np.float32)

print("RAW_SHAPE:", raw.shape)

processed = loader.format_data_to_train(raw)

print("PROCESSED_SHAPE:", processed.shape)
print("PROCESSED_DTYPE:", processed.dtype)

assert processed.ndim == 4
assert processed.shape[1:] == (1, 8, 52)
assert np.isfinite(processed).all()

print("PREPROCESSING_SUCCESS")
