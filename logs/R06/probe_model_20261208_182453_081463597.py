import os
import sys
import json
from pathlib import Path

import torch
import numpy as np

src = Path(os.environ["R06_SRC"])

sys.path.insert(0, str(src / "src"))

import utils
import helps_pro as pro

torch.manual_seed(42)

torch.set_num_threads(2)

model = utils.Model(
    number_of_class=8,
    dropout=0.65022470716520555
).cpu()

print("MODEL_SOURCE:", utils.__file__)

conv2d = sum(
    isinstance(m, torch.nn.Conv2d)
    for m in model.modules()
)

conv3d = sum(
    isinstance(m, torch.nn.Conv3d)
    for m in model.modules()
)

print("CONV2D_LAYERS:", conv2d)
print("CONV3D_LAYERS:", conv3d)

# Synthetic input: diagnostic only
x = torch.randn(8, 1, 14, 400)
y = torch.arange(8, dtype=torch.long)

model.train()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.0004
)

optimizer.zero_grad()

output = model(x)

print("INPUT_SHAPE:", list(x.shape))
print("OUTPUT_SHAPE:", list(output.shape))

assert output.shape == (8, 8)
assert torch.isfinite(output).all()

print("FORWARD=PASS")

params = {
    "device": torch.device("cpu"),
    "edl_used": 3,
    "class_n": 8,
    "evi_fun": "relu",
    "l": 0.1
}

loss = pro.edl_mse_loss(
    output, y, params
).mean()

assert torch.isfinite(loss)

print("EDL_LOSS:", loss.item())

loss.backward()

gradients = [
    p.grad
    for p in model.parameters()
    if p.requires_grad
]

assert all(
    g is not None
    and torch.isfinite(g).all().item()
    for g in gradients
)

print("BACKWARD=PASS")

before = model._output.weight.detach().clone()

optimizer.step()

assert not torch.equal(
    before,
    model._output.weight.detach()
)

print("OPTIMIZER_STEP=PASS")

summary = {
    "artifact": "R06",
    "device": "CPU",
    "parameters": sum(
        p.numel() for p in model.parameters()
    ),
    "conv2d_layers": conv2d,
    "conv3d_layers": conv3d,
    "input_shape": list(x.shape),
    "output_shape": list(output.shape),
    "edl_loss": float(loss.item()),
    "forward": "PASS",
    "backward": "PASS",
    "optimizer_step": "PASS",
    "synthetic_input": True,
    "real_emg_training": False,
    "paper_metric_reproduced": False
}

print(json.dumps(summary, indent=2))

print("R06_MODEL_SMOKE_SUCCESS")
