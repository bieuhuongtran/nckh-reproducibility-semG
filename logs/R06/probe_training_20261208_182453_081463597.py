import os
import sys
from pathlib import Path

src = Path(os.environ["R06_SRC"])

sys.path.insert(0, str(src / "src"))

sys.argv = [
    "train.py", "--edl", "3"
]

import train

print("DEVICE:", train.DEVICE)
print("DATA_PATH:", train.DATA_PATH)
print("MODEL_SOURCE:", train.utils.__file__)

required = Path(
    train.DATA_PATH
) / "s4/train/X.npy"

print("FIRST_REQUIRED_FILE:", required)
print("EXISTS:", required.exists())

if required.exists():
    print("DATA_PRESENT")
    print("STOP: Full training not requested in preflight.")
    sys.exit(0)

# Call original function without changing source.
# Expected to reach first missing input.
train.run_training({"sb_n": 4})
