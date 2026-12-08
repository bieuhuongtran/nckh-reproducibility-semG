import os
import sys
import json
import csv
import pickle
import difflib
import hashlib

from pathlib import Path

import numpy as np
import torch

src = Path(os.environ["R06_SRC"])
run = Path(os.environ["R06_RUN"])
att = Path(os.environ["R06_ATT7"])

torch.set_num_threads(2)

original = src / "src/helps_pre.py"

patched = att / "repaired_source/helps_pre.py"

before = original.read_text()

helper = """
def _audit_tensor_compatibility(array):
    a = np.asarray(array, dtype=np.float32)

    if a.ndim == 5:

        if a.shape[1:] != (1, 400, 2, 7):
            raise ValueError(
                "Unexpected 5D input: " + str(a.shape)
            )

        a = a.reshape(len(a), 1, 400, 14)

    elif a.ndim != 4:
        raise ValueError(
            "Unexpected input rank: " + str(a.shape)
        )

    return torch.from_numpy(a).permute(0, 1, 3, 2)

"""

after = before

replacements = [
    (
        "torch.from_numpy(np.array(X, dtype=np.float32)).permute(0, 1, 3, 2)",
        "_audit_tensor_compatibility(X)"
    ),
    (
        "torch.from_numpy(np.array(temp['x'], dtype=np.float32)).permute(0, 1, 3, 2)",
        "_audit_tensor_compatibility(temp['x'])"
    )
]

for old, new in replacements:

    assert after.count(old) == 1

    after = after.replace(old, new)

after += "\n" + helper

compile(after, str(patched), "exec")

patched.write_text(after)

patch = "".join(
    difflib.unified_diff(
        before.splitlines(keepends=True),
        after.splitlines(keepends=True),
        fromfile="original/helps_pre.py",
        tofile="repaired/helps_pre.py"
    )
)

(att / "compatibility.patch").write_text(patch)

record = {
    "repair_id": "R06-REP002",
    "previous_attempt": "A06",
    "category": "INTERNAL_TENSOR_INTERFACE_MISMATCH",
    "original_shape": ["N", 1, 400, 2, 7],
    "converted_shape": ["N", 1, 14, 400],
    "original_sha256": hashlib.sha256(
        original.read_bytes()
    ).hexdigest(),
    "patched_sha256": hashlib.sha256(
        patched.read_bytes()
    ).hexdigest(),
    "target_branch": "Released 2D CNN",
    "architecture_changed": False,
    "original_repository_modified": False,
    "paper_3D_architecture_equivalence_verified": False
}

(att / "repair_record.json").write_text(
    json.dumps(record, indent=2)
)

sys.path.insert(0, str(src / "src"))
sys.path.insert(0, str(patched.parent))

import helps_pre

assert Path(helps_pre.__file__).resolve() == \
    patched.resolve()

os.chdir(run)

rows = []

total = 0

for trial in range(1, 13):

    p = (
        run / "Processed"
        / f"S4_D1_T1_t{trial}.pkl"
    )

    with p.open("rb") as f:
        obj = pickle.load(f)

    original_x = np.asarray(obj["x"])
    original_y = np.asarray(obj["y"])

    x, y = helps_pre.load_data_test(
        data_path="/Processed/",
        sb_n=4,
        day_n=1,
        time_n=1,
        trial_n=trial,
        tcn_used=False
    )

    assert tuple(x.shape) == (
        len(original_y), 1, 14, 400
    )

    # Reverse reshape and permute.
    reconstructed = (
        x.numpy()
        .transpose(0, 1, 3, 2)
        .reshape(original_x.shape)
    )

    assert np.array_equal(
        reconstructed, original_x
    )

    assert np.array_equal(
        y, original_y
    )

    total += len(y)

    row = {
        "trial": trial,
        "windows": len(y),
        "input_shape": str(list(x.shape)),
        "values_preserved": True,
        "labels_preserved": True
    }

    rows.append(row)

    print(
        "TRIAL:", trial,
        "SHAPE:", list(x.shape),
        "EXACT_VALUE_PARITY=PASS",
        flush=True
    )

    del x, y, reconstructed, obj
    del original_x, original_y

assert total == 29693

# Test the other loader entry point.
loader = helps_pre.load_data(
    "/Processed/",
    4, [1], [1], [1],
    batch_size=16,
    shuffle=False,
    drop_last=False,
    num_workers=0,
    pin_memory=False
)

assert len(loader.dataset) == 2508

batch_x, batch_y = next(iter(loader))

assert tuple(batch_x.shape) == (16, 1, 14, 400)

with (att / "loader_manifest.csv").open(
    "w", newline=""
) as f:

    writer = csv.DictWriter(
        f, fieldnames=list(rows[0])
    )

    writer.writeheader()
    writer.writerows(rows)

summary = {
    "artifact": "R06",
    "trials_verified": 12,
    "total_windows": total,
    "exact_signal_value_parity": True,
    "exact_label_parity": True,
    "load_data_test": "PASS",
    "load_data_single_trial": "PASS",
    "real_emg": True,
    "principal_workflow_completed": False
}

(att / "summary.json").write_text(
    json.dumps(summary, indent=2)
)

print(json.dumps(summary, indent=2))

print("R06_A07_DATALOADER_SUCCESS")
