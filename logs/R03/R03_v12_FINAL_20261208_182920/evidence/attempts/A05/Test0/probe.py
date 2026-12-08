
import sys
import numpy as np
import json
import time
from pathlib import Path

import load_evaluation_dataset as loader

dataset = Path(sys.argv[1])
split = sys.argv[2]
output = Path(sys.argv[3])

subjects = (
    ["Male" + str(i) for i in range(15)]
    + ["Female" + str(i) for i in range(2)]
)

start = time.monotonic()

examples, labels = loader.read_data(
    str(dataset),
    type=split
)

assert len(examples) == 17
assert len(labels) == 17

total_windows = 0
total_recordings = 0
subject_results = []

for subject, x, y in zip(
    subjects, examples, labels
):

    assert len(x) == len(y) == 28

    subject_windows = 0

    for i, (recording, target) in enumerate(
        zip(x, y)
    ):

        arr = np.asarray(recording)
        target = np.asarray(target)

        raw_file = (
            dataset
            / subject
            / split
            / f"classe_{i}.dat"
        )

        raw_bytes = raw_file.stat().st_size

        assert raw_bytes % 16 == 0

        samples = raw_bytes // 16

        expected = max(
            0, (samples - 52) // 5 + 1
        )

        assert arr.ndim == 4
        assert arr.shape[1:] == (1, 8, 52)
        assert len(arr) == expected
        assert len(target) == len(arr)
        assert np.isfinite(arr).all()
        assert np.all(target == i % 7)

        subject_windows += len(arr)
        total_recordings += 1

    total_windows += subject_windows

    subject_results.append({
        "subject": subject,
        "windows": subject_windows
    })

    print(
        subject,
        "WINDOWS:", subject_windows,
        "PASS",
        flush=True
    )

summary = {
    "split": split,
    "subjects": len(examples),
    "recordings": total_recordings,
    "windows": total_windows,
    "shape_check": "PASS",
    "label_check": "PASS",
    "window_count_check": "PASS",
    "finite_check": "PASS",
    "elapsed_seconds": time.monotonic() - start,
    "subject_results": subject_results
}

output.write_text(
    json.dumps(summary, indent=2)
)

print(json.dumps(summary, indent=2))
print("PREPROCESSING_SUCCESS")
