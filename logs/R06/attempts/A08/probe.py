import os
import sys
import json
import csv
import time
import hashlib

from pathlib import Path

import numpy as np
import torch

from torch.utils.data import (
    TensorDataset, DataLoader
)

src = Path(os.environ["R06_SRC"])
run = Path(os.environ["R06_RUN"])
att7 = Path(os.environ["R06_ATT7"])
att = Path(os.environ["R06_ATT8"])

sys.path.insert(0, str(src / "src"))
sys.path.insert(
    0, str(att7 / "repaired_source")
)

import helps_pre
import helps_pro as pro
import utils

os.chdir(run)

torch.manual_seed(42)
np.random.seed(42)
torch.set_num_threads(2)

TRAIN = [1, 2, 4, 5, 7, 8, 10, 11]
VAL = [3, 6, 9, 12]

assert not set(TRAIN).intersection(VAL)

EPOCHS = 2
BATCH = 16
PER_CLASS_PER_TRIAL = 16

plan = {
    "subject": 4,
    "day": 1,
    "session": 1,
    "training_trials": TRAIN,
    "validation_trials": VAL,
    "epochs": EPOCHS,
    "batch_size": BATCH,
    "per_class_per_training_trial":
        PER_CLASS_PER_TRIAL,
    "seed": 42,
    "sample_weighting": "NONE",
    "scope": "Reduced real-data diagnostic",
    "paper_metric_comparison": False
}

(att / "experiment_plan.json").write_text(
    json.dumps(plan, indent=2)
)

def load_trial(trial):

    return helps_pre.load_data_test(
        data_path="/Processed/",
        sb_n=4,
        day_n=1,
        time_n=1,
        trial_n=trial,
        tcn_used=False
    )

# -------------------------------------
# Select deterministic training subset
# -------------------------------------

xs = []
ys = []
selection = []

available = 0

for trial in TRAIN:

    x, y = load_trial(trial)

    available += len(y)

    for c in range(8):

        ids = np.flatnonzero(y == c)

        assert len(ids) >= PER_CLASS_PER_TRIAL

        chosen = ids[
            np.linspace(
                0, len(ids)-1,
                PER_CLASS_PER_TRIAL,
                dtype=int
            )
        ]

        xs.append(x[chosen])
        ys.extend(y[chosen].tolist())

        for idx in chosen:

            selection.append({
                "trial": trial,
                "class": c,
                "window_index": int(idx)
            })

    del x, y

xtr = torch.cat(xs, dim=0)
ytr = torch.tensor(ys, dtype=torch.long)

assert available == 19742
assert len(ytr) == 1024

print("AVAILABLE_TRAIN_WINDOWS:", available)
print("USED_TRAIN_WINDOWS:", len(ytr))
print("TRAIN_CLASS_COUNTS:",
      torch.bincount(ytr).tolist())

with (att / "training_selection.csv").open(
    "w", newline=""
) as f:

    writer = csv.DictWriter(
        f, fieldnames=list(selection[0])
    )

    writer.writeheader()
    writer.writerows(selection)

loader = DataLoader(
    TensorDataset(xtr, ytr),
    batch_size=BATCH,
    shuffle=True,
    drop_last=False,
    num_workers=0
)

# -------------------------------------
# Original CNN and evidential loss
# -------------------------------------

model = utils.Model(
    number_of_class=8,
    dropout=0.65022470716520555
).cpu()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.0004,
    weight_decay=1e-4
)

loss_params = {
    "device": torch.device("cpu"),
    "edl_used": 3,
    "class_n": 8,
    "evi_fun": "relu",
    "l": 0.1
}

history = []

start = time.monotonic()

for epoch in range(1, EPOCHS+1):

    model.train()

    total_loss = 0.0
    total_correct = 0
    total = 0

    for step, (x, y) in enumerate(loader, 1):

        optimizer.zero_grad()

        logits = model(x)

        assert torch.isfinite(logits).all()

        loss = pro.edl_mse_loss(
            logits, y, loss_params
        ).mean()

        assert torch.isfinite(loss)

        loss.backward()

        optimizer.step()

        total_loss += loss.item()*len(y)

        total_correct += (
            logits.argmax(1) == y
        ).sum().item()

        total += len(y)

        if step % 16 == 0:

            print(
                "EPOCH:", epoch,
                "BATCH:", step,
                "/", len(loader),
                "LOSS:", loss.item(),
                flush=True
            )

    row = {
        "epoch": epoch,
        "train_loss": total_loss/total,
        "train_accuracy": (
            100*total_correct/total
        ),
        "windows": total
    }

    history.append(row)

    print(row, flush=True)

    (att / "training_history.json").write_text(
        json.dumps(history, indent=2)
    )

checkpoint = att / "diagnostic_checkpoint.pt"

torch.save(model.state_dict(), checkpoint)

print("REAL_EMG_TRAINING_COMPLETED")

# -------------------------------------
# Evaluate all held-out trial windows
# -------------------------------------

model.eval()

all_logits = []
all_y = []
trial_results = []

with torch.no_grad():

    for trial in VAL:

        x, y = load_trial(trial)

        outputs = []

        for i in range(0, len(y), 32):

            logits = model(x[i:i+32])

            assert torch.isfinite(logits).all()

            outputs.append(logits.cpu())

        logits = torch.cat(outputs)

        pred = logits.argmax(1).numpy()

        correct = int((pred == y).sum())

        trial_results.append({
            "trial": trial,
            "windows": len(y),
            "correct": correct,
            "accuracy_percent": (
                100*correct/len(y)
            )
        })

        all_logits.append(logits)
        all_y.append(y)

        print(
            "VALIDATION_TRIAL:",
            trial_results[-1],
            flush=True
        )

        del x

logits = torch.cat(all_logits)
targets = np.concatenate(all_y)

assert len(targets) == 9951

pred = logits.argmax(1).numpy()

correct = pred == targets

confusion = np.zeros(
    (8, 8), dtype=np.int64
)

np.add.at(
    confusion,
    (targets, pred), 1
)

# -------------------------------------
# Original uncertainty functions
# -------------------------------------

engine = utils.EngineTest(
    logits, targets
)

scores = engine.get_scores(
    "relu", 3
)

for key, values in scores.items():

    assert len(values) == len(targets)
    assert np.isfinite(values).all()

    print(
        "UNCERTAINTY:", key,
        "MEAN:", float(np.mean(values))
    )

# Exploratory selective prediction.
# Rank by the author's overall score.
order = np.argsort(
    scores["overall"],
    kind="stable"
)

coverage_results = []

for coverage in [1.0, 0.75, 0.50]:

    n = max(
        1, int(len(targets)*coverage)
    )

    retained = order[:n]

    row = {
        "requested_coverage": coverage,
        "retained_windows": n,
        "actual_coverage": n/len(targets),
        "selective_accuracy_percent":
            float(100*correct[retained].mean())
    }

    coverage_results.append(row)

    print("SELECTIVE_RESULT:", row)

# Save individual predictions.
with (att / "validation_predictions.csv").open(
    "w", newline=""
) as f:

    writer = csv.writer(f)

    writer.writerow([
        "trial",
        "window_index",
        "label",
        "prediction",
        "correct",
        *scores.keys()
    ])

    offset = 0

    for r in trial_results:

        for j in range(r["windows"]):

            k = offset+j

            writer.writerow([
                r["trial"],
                j,
                int(targets[k]),
                int(pred[k]),
                int(correct[k]),
                *[
                    float(scores[s][k])
                    for s in scores
                ]
            ])

        offset += r["windows"]

summary = {
    "artifact": "R06",
    "model": "Released 2D CNN",
    "real_emg": True,
    "training_windows": len(ytr),
    "available_training_windows": available,
    "validation_windows": len(targets),
    "epochs": EPOCHS,
    "validation_accuracy_percent":
        float(100*correct.mean()),
    "training_history": history,
    "trial_results": trial_results,
    "confusion_matrix": confusion.tolist(),
    "selective_prediction": coverage_results,
    "uncertainty_score": "overall",
    "score_unique_count":
        int(len(np.unique(scores["overall"]))),
    "checkpoint_sha256": hashlib.sha256(
        checkpoint.read_bytes()
    ).hexdigest(),
    "elapsed_seconds": time.monotonic()-start,
    "sample_weighting": "NONE",
    "independent_day_testing": False,
    "paper_metric_reproduced": False,
    "full_paper_reproduced": False
}

(att / "summary.json").write_text(
    json.dumps(summary, indent=2)
)

print(json.dumps(summary, indent=2))

print("R06_REAL_EMG_DIAGNOSTIC_SUCCESS")
