
import sys
import numpy as np
import load_evaluation_dataset as loader

print("LOADER:", loader.__file__)

examples, labels = loader.read_data(
    sys.argv[1],
    type="training0"
)

assert len(examples) == 17
assert len(labels) == 17

total = 0

for i, (x, y) in enumerate(
    zip(examples, labels)
):

    assert len(x) == len(y) == 28

    windows = sum(len(a) for a in x)

    total += windows

    print(
        "SUBJECT_INDEX:", i,
        "WINDOWS:", windows
    )

print("TOTAL_SUBJECTS:", len(examples))
print("TOTAL_WINDOWS:", total)
print("FULL_TRAINING_LOADER_SUCCESS")
