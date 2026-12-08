
import sys
import numpy as np
import load_evaluation_dataset as loader

print("NumPy:", np.__version__)
print("Loader:", loader.__file__)

raw = np.fromfile(
    sys.argv[1],
    dtype=np.int16
).astype(np.float32)

print("RAW_SHAPE:", raw.shape)

processed = loader.format_data_to_train(raw)

print("PROCESSED_SHAPE:", processed.shape)
print("PROCESSED_DTYPE:", processed.dtype)
print("FINITE:", np.isfinite(processed).all())

expected_windows = (raw.size // 8 - 52) // 5 + 1

assert processed.shape == (
    expected_windows, 1, 8, 52
)

assert np.isfinite(processed).all()

print("EXPECTED_WINDOWS:", expected_windows)
print("PREPROCESSING_SUCCESS")
