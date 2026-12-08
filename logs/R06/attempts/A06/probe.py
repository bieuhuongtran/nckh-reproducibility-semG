import os
import sys
import numpy as np
import pandas as pd

from pathlib import Path

src = Path(os.environ["R06_SRC"])
run = Path(os.environ["R06_RUN"])

sys.path.insert(0, str(src / "src"))

import helps_pre

os.chdir(run)

p = run / "Processed/S4_D1_T1_t1.pkl"

obj = pd.read_pickle(p)

print("PKL_SHAPE:", np.asarray(obj["x"]).shape)

print("LOADER_SOURCE:", helps_pre.__file__)

x, y = helps_pre.load_data_test(
    data_path="/Processed/",
    sb_n=4,
    day_n=1,
    time_n=1,
    trial_n=1,
    tcn_used=False
)

print("LOADED_INPUT:", x.shape)
print("LOADED_LABEL:", y.shape)

assert x.ndim == 4

assert tuple(x.shape[1:]) == (1, 14, 400)

print("R06_ORIGINAL_DATALOADER_SUCCESS")
