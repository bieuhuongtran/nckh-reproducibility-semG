
import sys
import csv
import json
import numpy as np
from pathlib import Path
from collections import Counter

import load_pre_training_dataset as loader

dataset = Path(sys.argv[1])
output = Path(sys.argv[2])

subjects = (
    ["Male" + str(i) for i in range(12)]
    + ["Female" + str(i) for i in range(7)]
)

trace = []
original_fromfile = np.fromfile

with (output / "file_read_trace.csv").open(
    "w", newline=""
) as f:

    writer = csv.writer(f)
    writer.writerow(["read_index", "path", "values"])

    def traced_fromfile(file, *args, **kwargs):

        arr = original_fromfile(
            file, *args, **kwargs
        )

        path = str(
            Path(file).relative_to(dataset)
        )

        trace.append(path)

        writer.writerow([
            len(trace),
            path,
            arr.size
        ])

        f.flush()

        return arr

    np.fromfile = traced_fromfile

    try:

        examples, labels = loader.read_data(
            str(dataset)
        )

    finally:

        np.fromfile = original_fromfile

assert len(examples) == 19
assert len(labels) == 19
assert len(trace) == 532

results = []

for index, subject in enumerate(subjects):

    x = examples[index]
    y = labels[index]

    assert len(x) == len(y) == 28

    paths = trace[index*28:(index+1)*28]

    expected_paths = [
        f"{subject}/training0/classe_{i}.dat"
        for i in range(28)
    ]

    windows = 0
    mismatch = 0
    classes = Counter()

    for i, (recording, target) in enumerate(
        zip(x, y)
    ):

        arr = np.asarray(recording)
        target = np.asarray(target)

        assert arr.ndim == 4
        assert arr.shape[1:] == (1, 8, 52)
        assert len(arr) == len(target)
        assert np.isfinite(arr).all()

        windows += len(arr)

        classes.update(
            target.astype(int).tolist()
        )

        if not np.all(target == i % 7):
            mismatch += 1

    integrity = (
        "PASS"
        if paths == expected_paths
        and mismatch == 0
        and len(classes) == 7
        else "FAIL"
    )

    result = {
        "subject": subject,
        "windows": windows,
        "file_reads": len(paths),
        "unique_files": len(set(paths)),
        "classes_present": sorted(classes),
        "class_distribution": dict(classes),
        "label_mismatch_recordings": mismatch,
        "integrity": integrity
    }

    results.append(result)

    print(
        subject,
        "| Windows:", windows,
        "| Unique files:", len(set(paths)),
        "| Classes:", sorted(classes),
        "| Integrity:", integrity,
        flush=True
    )

summary = {
    "execution_status": "SUCCESS",
    "subjects": len(results),
    "total_windows": sum(
        r["windows"] for r in results
    ),
    "total_file_reads": len(trace),
    "unique_files_read": len(set(trace)),
    "expected_unique_files": 532,
    "missing_unique_files": 532 - len(set(trace)),
    "integrity_pass_subjects": sum(
        r["integrity"] == "PASS"
        for r in results
    ),
    "integrity_fail_subjects": sum(
        r["integrity"] == "FAIL"
        for r in results
    ),
    "subject_results": results
}

summary["data_integrity"] = (
    "PASS"
    if summary["integrity_fail_subjects"] == 0
    and len(set(trace)) == 532
    else "FAIL"
)

(output / "pretraining_summary.json").write_text(
    json.dumps(summary, indent=2)
)

print(json.dumps(summary, indent=2))

print("PRETRAINING_EXECUTION_SUCCESS")
print("DATA_INTEGRITY=" + summary["data_integrity"])
