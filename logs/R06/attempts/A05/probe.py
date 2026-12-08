import os
import sys
import json
import csv
import pickle
import time
import hashlib
import difflib
import importlib.util

from pathlib import Path

import numpy as np
from scipy.io import loadmat

src = Path(os.environ["R06_SRC"])
att = Path(os.environ["R06_ATT"])
run = Path(os.environ["R06_RUN"])

start = time.monotonic()

def sha256(p):
    h = hashlib.sha256()

    with p.open("rb") as f:
        for chunk in iter(
            lambda: f.read(1024 * 1024), b""
        ):
            h.update(chunk)

    return h.hexdigest()

raw = run / "s4/S4_D1_T1.mat"

expected_hash = (
    "8314d9cd69a19701c09803801c74c567"
    "355b1e52be58afbe93a9e50631a3c2d0"
)

assert sha256(raw) == expected_hash

print("RAW_DATA_SHA256=PASS")

original = src / "data/data_pre.py"

patched = att / "repaired_source/data_pre.py"

before = original.read_text()

lines = before.splitlines(keepends=True)

matches = [
    i for i, line in enumerate(lines)
    if "segdata = np.reshape(" in line
]

assert len(matches) == 1

i = matches[0]

assert "\t" in lines[i]

assert "temp.append(" in lines[i+1]

# Match indentation of the next statement.
indent = lines[i+1][
    :len(lines[i+1])-len(lines[i+1].lstrip())
]

lines[i] = indent + lines[i].lstrip()

after = "".join(lines)

compile(after, str(patched), "exec")

patched.write_text(after)

patch = "".join(
    difflib.unified_diff(
        before.splitlines(keepends=True),
        after.splitlines(keepends=True),
        fromfile="original/data_pre.py",
        tofile="repaired/data_pre.py"
    )
)

(att / "compatibility.patch").write_text(patch)

record = {
    "repair_id": "R06-REP001",
    "previous_attempt": "A04",
    "category": "SYNTAX_INDENTATION",
    "changed_lines": 1,
    "original_sha256": sha256(original),
    "patched_sha256": sha256(patched),
    "scientific_logic_changed": False,
    "original_repository_modified": False
}

(att / "repair_record.json").write_text(
    json.dumps(record, indent=2)
)

print(patch)
print("SYNTAX_REPAIR=PASS")

# =====================================
# Execute author's preprocessing
# =====================================

sys.argv = [
    str(patched),
    "--data_path", str(run)
]

spec = importlib.util.spec_from_file_location(
    "data_pre", patched
)

module = importlib.util.module_from_spec(spec)

spec.loader.exec_module(module)

params = {
    "data_num": 6,
    "day_list": [1],
    "sb_list": [4],
    "class_list": [0, 1, 3, 4, 6, 9, 10, 11],
    "channel_list": list(range(1, 16)),
    "trial_list": list(range(1, 13)),
    "time_list": [1],
    "fs": 2000,
    "ws": 200,
    "ratio_non_overlap": 0.1,
    "folder": "/Processed/"
}

(att / "parameters.json").write_text(
    json.dumps(params, indent=2)
)

print("PREPROCESSING_START", flush=True)

module.prepare_data(params)

print("AUTHOR_PREPROCESSING_COMPLETED")

# =====================================
# Validate real preprocessing output
# =====================================

mat = loadmat(
    raw,
    variable_names=[
        "emg",
        "restimulus",
        "rerepetition"
    ]
)

emg = mat["emg"]
labels = mat["restimulus"].reshape(-1)
trials = mat["rerepetition"].reshape(-1)

valid = np.where(emg.any(axis=0))[0]

assert len(valid) == 14

wl = 400
stride = 40

rows = []

total = 0

all_classes = np.zeros(8, dtype=np.int64)

for trial in range(1, 13):

    p = (
        run / "Processed"
        / f"S4_D1_T1_t{trial}.pkl"
    )

    assert p.is_file(), str(p)

    # Only read files generated in this run.
    with p.open("rb") as f:
        obj = pickle.load(f)

    x = np.asarray(obj["x"])
    y = np.asarray(obj["y"])

    assert x.ndim == 5
    assert x.shape[1:] == (1, 400, 2, 7)
    assert len(x) == len(y)
    assert np.isfinite(x).all()
    assert np.isfinite(y).all()

    expected_labels = []

    offset = 0

    # Independent verification of every window.
    for class_index, original_class in enumerate(
        params["class_list"]
    ):

        mask = (
            (trials == trial)
            & (labels == original_class)
        )

        samples = emg[mask][:, valid]

        if original_class == 0:
            samples = samples[:6 * params["fs"]]

        starts = range(
            0, len(samples) - wl, stride
        )

        count = len(starts)

        expected_labels.extend(
            [class_index] * count
        )

        for j in starts:

            expected = samples[
                j:j+wl
            ].reshape(1, 400, 2, 7)

            assert np.array_equal(
                x[offset], expected
            ), (trial, class_index, offset)

            offset += 1

    assert len(x) == offset

    assert np.array_equal(
        y, np.asarray(expected_labels)
    )

    counts = np.bincount(
        y.astype(np.int64), minlength=8
    )

    all_classes += counts

    total += len(x)

    row = {
        "trial": trial,
        "windows": len(x),
        "shape": str(list(x.shape)),
        "dtype": str(x.dtype),
        "file_bytes": p.stat().st_size,
        "sha256": sha256(p),
        "class_counts": json.dumps(counts.tolist()),
        "window_values_check": "PASS",
        "labels_check": "PASS"
    }

    rows.append(row)

    print(
        "TRIAL:", trial,
        "WINDOWS:", len(x),
        "CLASSES:", counts.tolist(),
        "CHECK=PASS",
        flush=True
    )

    del x, y, obj

assert len(rows) == 12

with (att / "processed_manifest.csv").open(
    "w", newline=""
) as f:

    writer = csv.DictWriter(
        f, fieldnames=list(rows[0])
    )

    writer.writeheader()
    writer.writerows(rows)

summary = {
    "artifact": "R06",
    "subject": 4,
    "day": 1,
    "session": 1,
    "trials": len(rows),
    "total_windows": total,
    "class_counts": all_classes.tolist(),
    "window_shape": [1, 400, 2, 7],
    "window_size_samples": wl,
    "stride_samples": stride,
    "overlap": 0.9,
    "raw_sha256": expected_hash,
    "all_window_values_verified": True,
    "all_labels_verified": True,
    "synthetic_input": False,
    "full_dataset_preprocessed": False,
    "elapsed_seconds": time.monotonic() - start
}

(att / "summary.json").write_text(
    json.dumps(summary, indent=2)
)

print(json.dumps(summary, indent=2))

print("R06_REAL_PREPROCESSING_SUCCESS")

