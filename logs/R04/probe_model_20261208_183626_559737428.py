import os
import json
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn

from LongTermClassificationMain.Models.raw_TCN import (
    TemporalConvNet
)

from LongTermClassificationMain.Models.raw_TCN_Transfer_Learning import (
    SourceNetwork,
    TargetNetwork
)

from LongTermClassificationMain.Models.model_utils import (
    ReversalGradientLayerF
)

output = Path(os.environ["R04_ATT"])

torch.manual_seed(42)
np.random.seed(42)
torch.set_num_threads(2)

print("TORCH:", torch.__version__)
print("NUMPY:", np.__version__)
print("DEVICE=CPU")
print("SYNTHETIC_DIAGNOSTIC=YES")

config = {
    "num_kernels": [16, 32, 64],
    "number_of_class": 11,
    "input_channel": 1,
    "kernel_size": (4, 10)
}

# 10 EMG channels, 150 samples
x = torch.randn(16, 1, 10, 150)

y = torch.arange(16) % 11

domains = torch.arange(16) % 2

criterion = nn.CrossEntropyLoss()

results = {}

def test_step(name, model, domain_loss=False):

    model.train()

    optimizer = torch.optim.Adam(
        filter(
            lambda p: p.requires_grad,
            model.parameters()
        ),
        lr=0.001316,
        betas=(0.5, 0.999)
    )

    optimizer.zero_grad()

    if domain_loss:

        logits, domain_logits = model(
            x,
            get_all_tasks_output=True,
            lambda_value=1.0
        )

        assert domain_logits.shape == (16, 2)
        assert torch.isfinite(domain_logits).all()

        loss = (
            criterion(logits, y)
            + 0.1 * criterion(domain_logits, domains)
        )

    else:

        logits = model(x)
        loss = criterion(logits, y)

    assert logits.shape == (16, 11)
    assert torch.isfinite(logits).all()
    assert torch.isfinite(loss)

    print(name, "FORWARD=PASS")

    loss.backward()

    active = [
        p for p in model.parameters()
        if p.requires_grad and p.grad is not None
    ]

    assert active

    assert all(
        torch.isfinite(p.grad).all().item()
        for p in active
    )

    print(name, "BACKWARD=PASS")

    before = [
        p.detach().clone() for p in active
    ]

    optimizer.step()

    updated = any(
        not torch.equal(a, p.detach())
        for a, p in zip(before, active)
    )

    assert updated

    print(name, "OPTIMIZER_STEP=PASS")

    result = {
        "parameters": sum(
            p.numel() for p in model.parameters()
        ),
        "trainable_parameters": sum(
            p.numel() for p in model.parameters()
            if p.requires_grad
        ),
        "output_shape": list(logits.shape),
        "loss": float(loss.item()),
        "finite_gradients": True,
        "weights_updated": True,
        "domain_loss_enabled": domain_loss,
        "status": "PASS"
    }

    results[name] = result

    print(json.dumps(result, indent=2))

    (output / "partial_summary.json").write_text(
        json.dumps(results, indent=2)
    )

# -------------------------------------
# 1. Original baseline TCN
# -------------------------------------

baseline = TemporalConvNet(**config).cpu()

test_step("BASELINE_TCN", baseline)

# -------------------------------------
# 2. Gradient Reversal Layer
# -------------------------------------

z = torch.tensor(
    [1.0, 2.0, 3.0],
    requires_grad=True
)

reversed_z = ReversalGradientLayerF.grad_reverse(
    z, 0.5
)

assert torch.equal(reversed_z.detach(), z.detach())

reversed_z.sum().backward()

assert torch.allclose(
    z.grad,
    torch.full_like(z, -0.5)
)

results["gradient_reversal"] = {
    "forward_identity": True,
    "expected_gradient": [-0.5, -0.5, -0.5],
    "observed_gradient": z.grad.tolist(),
    "status": "PASS"
}

print("GRADIENT_REVERSAL=PASS")

# -------------------------------------
# 3. Source network
# -------------------------------------

source = SourceNetwork(**config).cpu()

test_step(
    "SOURCE_NETWORK",
    source,
    domain_loss=True
)

# Diagnostic weights, NOT author checkpoint
source_weights = {
    k: v.detach().clone()
    for k, v in source.state_dict().items()
}

# -------------------------------------
# 4. Target network
# -------------------------------------

target = TargetNetwork(
    weight_pre_trained_convNet=source_weights,
    size_image=(10, 150),
    **config
).cpu()

test_step("TARGET_NETWORK", target)

# -------------------------------------
# Final evidence
# -------------------------------------

summary = {
    "artifact": "R04",
    "device": "CPU",
    "auditor_seed": 42,
    "input_shape": list(x.shape),
    "classes": 11,
    "results": results,
    "synthetic_input": True,
    "diagnostic_source_weights": True,
    "real_emg_training": False,
    "principal_workflow_completed": False,
    "paper_metric_reproduced": False
}

(output / "summary.json").write_text(
    json.dumps(summary, indent=2)
)

print(json.dumps(summary, indent=2))

print("R04_MODEL_DIAGNOSTIC_SUCCESS")
