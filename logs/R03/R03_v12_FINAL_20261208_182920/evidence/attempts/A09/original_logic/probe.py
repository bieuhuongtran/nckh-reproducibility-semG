
import sys
import json
import time
import gc
import numpy as np
import torch

from pathlib import Path

sys.path.append(sys.argv[1])

import load_pre_training_dataset as preloader
import load_evaluation_dataset as evalloader

import evaluate_target_network_on_evaluation as evaluator

root = Path(sys.argv[2])
output = Path(sys.argv[3])
variant = sys.argv[4]

torch.manual_seed(42)
np.random.seed(42)

print("VARIANT:", variant)
print("PRETRAINING_LOADER:", preloader.__file__)

# =====================================
# 1. Pretraining data
# =====================================

examples, labels = preloader.read_data(
    str(root / "PreTrainingDataset")
)

assert len(examples) == 19
assert len(labels) == 19

distribution = np.zeros(7, dtype=np.int64)

for subject in labels:

    for recording in subject:

        distribution += np.bincount(
            np.asarray(recording, dtype=int),
            minlength=7
        )

print("PRETRAIN_CLASS_COUNTS:",
      distribution.tolist())

# =====================================
# 2. Original pretraining function
# =====================================

original_pretrain = evaluator.pre_train_model
coverage = {}

def capped_pretraining(*args, **kwargs):

    kwargs["num_epochs"] = 5

    loaders = kwargs["dataloaders"]

    for phase in ["train", "val"]:

        coverage[phase] = [
            {
                "subject_index": i,
                "windows": len(dl.dataset),
                "batch_size": dl.batch_size,
                "batches": len(dl),
                "drop_last": dl.drop_last
            }
            for i, dl in enumerate(loaders[phase])
        ]

    (output / "pretraining_coverage.json").write_text(
        json.dumps(coverage, indent=2)
    )

    return original_pretrain(*args, **kwargs)

evaluator.pre_train_model = capped_pretraining

print("PRETRAINING_START", flush=True)

start = time.monotonic()

evaluator.calculate_pre_training(
    examples, labels
)

pretraining_seconds = time.monotonic() - start

evaluator.pre_train_model = original_pretrain

assert Path(
    "convnet_weights/"
    "best_pre_train_weights_target_raw.pt"
).exists()

print("PRETRAINING_SUCCESS")

del examples, labels
gc.collect()

# =====================================
# 3. Evaluation dataset: Male0
# =====================================

def load_subject(split):

    x = []
    y = []

    for i in range(28):

        file = (
            root / "EvaluationDataset"
            / "Male0" / split
            / f"classe_{i}.dat"
        )

        raw = np.fromfile(
            file, dtype=np.int16
        ).astype(np.float32)

        processed = evalloader.format_data_to_train(
            raw
        )

        x.append(processed)

        y.append(
            (i % 7) + np.zeros(len(processed))
        )

    return evalloader.shift_electrodes(x, y)

xtr, ytr = load_subject("training0")
xt0, yt0 = load_subject("Test0")
xt1, yt1 = load_subject("Test1")

assert sum(map(len, xtr)) == 5309
assert sum(map(len, xt0)) == 5313
assert sum(map(len, xt1)) == 5310

# =====================================
# 4. Fine-tuning official target network
# =====================================

torch.manual_seed(42)
np.random.seed(42)

holder = {}
original_train = evaluator.train_model

def capped_finetuning(*args, **kwargs):

    kwargs["num_epochs"] = 26

    model = original_train(*args, **kwargs)

    holder["model"] = model

    torch.save(
        model.state_dict(),
        output / "target_checkpoint.pt"
    )

    return model

evaluator.train_model = capped_finetuning

print("FINETUNING_START", flush=True)

a0, a1 = evaluator.calculate_fitness(
    [xtr], [ytr],
    [xt0], [yt0],
    [xt1], [yt1],
    learning_rate=0.002335721469090121,
    training_cycle=4
)

evaluator.train_model = original_train

# =====================================
# 5. Independent full-recording evaluation
# =====================================

model = holder["model"]
model.eval()

def full_evaluation(x, y):

    data = torch.utils.data.TensorDataset(
        torch.tensor(
            np.concatenate(x),
            dtype=torch.float32
        ),
        torch.tensor(
            np.concatenate(y),
            dtype=torch.long
        )
    )

    batches = torch.utils.data.DataLoader(
        data,
        batch_size=256,
        shuffle=False
    )

    correct = 0
    total = 0

    confusion = np.zeros((7, 7), dtype=np.int64)

    with torch.no_grad():

        for inputs, target in batches:

            logits = model(inputs)

            assert torch.isfinite(logits).all()

            pred = logits.argmax(dim=1)

            correct += (
                pred == target
            ).sum().item()

            total += len(target)

            np.add.at(
                confusion,
                (target.numpy(), pred.numpy()),
                1
            )

    return {
        "correct": correct,
        "windows": total,
        "accuracy_percent": 100 * correct / total,
        "confusion_matrix": confusion.tolist()
    }

test0 = full_evaluation(xt0, yt0)
test1 = full_evaluation(xt1, yt1)

summary = {
    "variant": variant,
    "pretraining_class_distribution":
        distribution.tolist(),
    "pretraining_seconds": pretraining_seconds,
    "author_test0_accuracy": float(a0[0]),
    "author_test1_accuracy": float(a1[0]),
    "full_test0": test0,
    "full_test1": test1,
    "mean_full_accuracy": (
        test0["accuracy_percent"]
        + test1["accuracy_percent"]
    ) / 2,
    "seed": 42,
    "pretraining_epochs": 5,
    "fine_tuning_epoch_cap": 26,
    "full_paper_benchmark": False
}

(output / "summary.json").write_text(
    json.dumps(summary, indent=2)
)

print(json.dumps(summary, indent=2))
print("A09_VARIANT_SUCCESS")
