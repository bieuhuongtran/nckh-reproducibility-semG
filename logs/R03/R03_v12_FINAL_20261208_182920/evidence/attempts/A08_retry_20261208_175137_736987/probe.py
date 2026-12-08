
import sys
import time
import json
import numpy as np
import torch
from pathlib import Path

sys.path.append(sys.argv[1])

import load_evaluation_dataset as loader
import evaluate_source_network_on_evaluation as evaluator

dataset = Path(sys.argv[2])
output = Path(sys.argv[3])

torch.manual_seed(42)
np.random.seed(42)

print("DEVICE=CPU")
print("TORCH_VERSION:", torch.__version__)
print("LOADER:", loader.__file__)
print("EVALUATOR:", evaluator.__file__)

# =====================================
# 1. Load Male0 real EMG data
# =====================================

def load_subject(split):

    print("LOADING:", split, flush=True)

    examples = []
    labels = []

    for i in range(28):

        raw = np.fromfile(
            dataset / "Male0" / split
            / f"classe_{i}.dat",
            dtype=np.int16
        ).astype(np.float32)

        processed = loader.format_data_to_train(
            raw
        )

        examples.append(processed)

        labels.append(
            (i % 7) + np.zeros(len(processed))
        )

    examples, labels = loader.shift_electrodes(
        examples, labels
    )

    print(
        split,
        "WINDOWS:",
        sum(map(len, examples)),
        flush=True
    )

    return examples, labels


x_train, y_train = load_subject("training0")
x_test0, y_test0 = load_subject("Test0")
x_test1, y_test1 = load_subject("Test1")

assert sum(map(len, x_train)) == 5309
assert sum(map(len, x_test0)) == 5313
assert sum(map(len, x_test1)) == 5310

print("DATA_PARITY_WITH_A05=PASS")

# =====================================
# 2. Capture trained model
# =====================================

holder = {}

original_train_model = evaluator.train_model

def capture_train_model(*args, **kwargs):

    model = original_train_model(
        *args, **kwargs
    )

    holder["model"] = model

    torch.save(
        model.state_dict(),
        output / "trained_checkpoint.pt"
    )

    print("CHECKPOINT_SAVED", flush=True)

    return model

evaluator.train_model = capture_train_model

# =====================================
# 3. Run author's training function
# =====================================

print("TRAINING_START", flush=True)

start = time.monotonic()

try:

    accuracy0, accuracy1 = (
        evaluator.calculate_fitness(
            [x_train], [y_train],
            [x_test0], [y_test0],
            [x_test1], [y_test1],
            learning_rate=0.002335721469090121,
            training_cycle=4
        )
    )

finally:

    evaluator.train_model = original_train_model

elapsed = time.monotonic() - start

assert len(accuracy0) == 1
assert len(accuracy1) == 1
assert "model" in holder

print("AUTHOR_WORKFLOW_SUCCESS")

# =====================================
# 4. Evaluate original and full scope
# =====================================

model = holder["model"]
model.eval()

def evaluate_recordings(
    examples, labels, recording_count
):

    x = np.concatenate(
        examples[:recording_count]
    )

    y = np.concatenate(
        labels[:recording_count]
    )

    data = torch.utils.data.TensorDataset(
        torch.tensor(x, dtype=torch.float32),
        torch.tensor(y, dtype=torch.long)
    )

    batches = torch.utils.data.DataLoader(
        data,
        batch_size=256,
        shuffle=False
    )

    correct = 0
    total = 0

    confusion = np.zeros(
        (7, 7), dtype=np.int64
    )

    with torch.no_grad():

        for inputs, targets in batches:

            logits = model(inputs)

            assert torch.isfinite(logits).all()

            predictions = logits.argmax(dim=1)

            correct += int(
                (predictions == targets).sum()
            )

            total += len(targets)

            np.add.at(
                confusion,
                (
                    targets.numpy(),
                    predictions.numpy()
                ),
                1
            )

    return {
        "recordings": recording_count,
        "windows": total,
        "correct": correct,
        "accuracy_percent": (
            100.0 * correct / total
        ),
        "class_counts": np.bincount(
            y.astype(int),
            minlength=7
        ).tolist(),
        "confusion_matrix": confusion.tolist()
    }


test0_original = evaluate_recordings(
    x_test0, y_test0, 17
)

test1_original = evaluate_recordings(
    x_test1, y_test1, 17
)

test0_full = evaluate_recordings(
    x_test0, y_test0, 28
)

test1_full = evaluate_recordings(
    x_test1, y_test1, 28
)

summary = {
    "subject": "Male0",
    "device": "CPU",
    "transfer_learning": False,
    "training_cycle": 4,
    "repetitions": 1,
    "auditor_seed": 42,
    "author_workflow_completed": True,
    "author_test0_accuracy": float(accuracy0[0]),
    "author_test1_accuracy": float(accuracy1[0]),
    "test0_original_scope": test0_original,
    "test1_original_scope": test1_original,
    "test0_full_scope": test0_full,
    "test1_full_scope": test1_full,
    "test0_scope_difference_pp": (
        test0_full["accuracy_percent"]
        - test0_original["accuracy_percent"]
    ),
    "test1_scope_difference_pp": (
        test1_full["accuracy_percent"]
        - test1_original["accuracy_percent"]
    ),
    "training_and_author_test_seconds": elapsed,
    "full_paper_benchmark": False,
    "paper_metric_comparison": False
}

(output / "training_summary.json").write_text(
    json.dumps(summary, indent=2)
)

print(json.dumps(summary, indent=2))
print("A08_TRAINING_AND_TESTING_SUCCESS")
