
import sys
import json
import numpy as np
import torch
from pathlib import Path

import load_evaluation_dataset as loader

sys.path.append(sys.argv[1])

from source_network_raw_emg_enhanced import Net

dataset = Path(sys.argv[2])
output = Path(sys.argv[3])

torch.manual_seed(42)
np.random.seed(42)

device = torch.device(
    "cuda" if torch.cuda.is_available()
    else "cpu"
)

print("DEVICE:", device)
print("LOADER:", loader.__file__)

examples = []
labels = []

for i in range(28):

    raw = np.fromfile(
        dataset / f"classe_{i}.dat",
        dtype=np.int16
    ).astype(np.float32)

    processed = loader.format_data_to_train(raw)

    examples.append(processed)

    labels.append(
        np.full(len(processed), i % 7)
    )

examples, labels = loader.shift_electrodes(
    examples, labels
)

x = np.concatenate([
    np.asarray(examples[i])[:8]
    for i in range(7)
])

y = np.concatenate([
    np.asarray(labels[i])[:8]
    for i in range(7)
])

x = torch.tensor(
    x, dtype=torch.float32, device=device
)

y = torch.tensor(
    y, dtype=torch.long, device=device
)

assert tuple(x.shape) == (56, 1, 8, 52)
assert len(torch.unique(y)) == 7

model = Net(number_of_class=7).to(device)

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.002335721469090121
)

criterion = torch.nn.CrossEntropyLoss(
    reduction="sum"
)

model.train()

initial_weights = [
    p.detach().clone()
    for p in model.parameters()
]

optimizer.zero_grad()

logits = model(x)

assert tuple(logits.shape) == (56, 7)
assert torch.isfinite(logits).all()

print("FORWARD=PASS")

loss = criterion(logits, y)

assert torch.isfinite(loss)

loss.backward()

grads = [
    p.grad
    for p in model.parameters()
    if p.requires_grad
]

assert all(g is not None for g in grads)

assert all(
    torch.isfinite(g).all().item()
    for g in grads
)

print("BACKWARD=PASS")

optimizer.step()

updated = any(
    not torch.equal(old, new.detach())
    for old, new in zip(
        initial_weights,
        model.parameters()
    )
)

assert updated

print("OPTIMIZER_STEP=PASS")

model.eval()

with torch.no_grad():
    predictions = model(x)

assert torch.isfinite(predictions).all()

torch.save(
    model.state_dict(),
    output / "smoke_checkpoint.pt"
)

summary = {
    "device": str(device),
    "input_shape": list(x.shape),
    "output_shape": list(logits.shape),
    "parameters": sum(
        p.numel() for p in model.parameters()
    ),
    "forward": "PASS",
    "backward": "PASS",
    "optimizer_step": "PASS",
    "finite_gradients": True,
    "weights_updated": updated,
    "loss": float(loss.item()),
    "auditor_seed": 42,
    "scope": "Single-minibatch diagnostic",
    "full_training": False,
    "paper_metric_comparison": False
}

(output / "cnn_smoke_summary.json").write_text(
    json.dumps(summary, indent=2)
)

print(json.dumps(summary, indent=2))
print("CNN_SMOKE_SUCCESS")
