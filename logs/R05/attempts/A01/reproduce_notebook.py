import ast
import csv
import json
import math
import os
import time
import hashlib
from pathlib import Path

import numpy as np
import matplotlib
import matplotlib.pyplot as plt

att = Path(os.environ["R05_ATT"])
start = time.monotonic()

nb = json.loads(
    Path("Divergence-Figures.ipynb").read_text()
)

ns = {"__name__": "__main__"}
results = []

# Fixed before execution.
# Applies only to stored notebook statistics.
ABS_TOL = 1e-5

print("NUMPY:", np.__version__)
print("MATPLOTLIB:", matplotlib.__version__)
print("ABS_TOL:", ABS_TOL)

for p in sorted(Path("data").glob("*.npy")):

    a = np.load(p, allow_pickle=False)

    assert a.size > 0
    assert np.isfinite(a).all()

    print(
        "DATA:", p.name,
        "SHAPE:", a.shape,
        "DTYPE:", a.dtype,
        flush=True
    )

for i, cell in enumerate(nb["cells"]):

    if cell["cell_type"] != "code":
        continue

    source = "".join(cell["source"])

    if not source.strip():
        continue

    print("RUNNING_CELL:", i, flush=True)

    # Jupyter display magic only.
    if source.strip() == "%matplotlib inline":
        print("DISPLAY_MAGIC_HANDLED_BY_AGG")
        continue

    tree = ast.parse(source)

    if tree.body and isinstance(
        tree.body[-1], ast.Expr
    ):

        prefix = ast.Module(
            body=tree.body[:-1],
            type_ignores=[]
        )

        exec(
            compile(prefix, f"cell_{i}", "exec"),
            ns
        )

        value = eval(
            compile(
                ast.Expression(tree.body[-1].value),
                f"cell_{i}",
                "eval"
            ),
            ns
        )

    else:

        exec(
            compile(tree, f"cell_{i}", "exec"),
            ns
        )

        value = None

    if 4 <= i <= 10:

        ref = ast.literal_eval(
            "".join(
                cell["outputs"][0]["data"]["text/plain"]
            )
        )

        observed = tuple(float(x) for x in value)

        for name, expected, actual in zip(
            ["mean", "std"], ref, observed
        ):

            error = abs(actual - expected)

            passed = math.isclose(
                expected,
                actual,
                abs_tol=ABS_TOL,
                rel_tol=0.0
            )

            row = {
                "cell": i,
                "expression": source.strip(),
                "metric": name,
                "reference": expected,
                "observed": actual,
                "absolute_error": error,
                "pass": passed
            }

            results.append(row)

            print(row, flush=True)

    if i == 11:

        reference_shape = ast.literal_eval(
            "".join(
                cell["outputs"][0]["data"]["text/plain"]
            )
        )

        assert value == reference_shape

        print("REFERENCE_SHAPES=PASS")

    if i >= 12:
        plt.close("all")

    print("CELL_COMPLETED:", i, flush=True)

assert len(results) == 14

with (att / "numeric_comparison.csv").open(
    "w", newline=""
) as f:

    writer = csv.DictWriter(
        f, fieldnames=list(results[0])
    )

    writer.writeheader()
    writer.writerows(results)

figures = []

for p in sorted(Path(".").glob("divergences*")):

    if p.is_file():

        figures.append({
            "file": p.name,
            "bytes": p.stat().st_size,
            "sha256": hashlib.sha256(
                p.read_bytes()
            ).hexdigest()
        })

assert Path("divergences-5.png").exists()

(att / "figure_manifest.json").write_text(
    json.dumps(figures, indent=2)
)

summary = {
    "artifact": "R05",
    "component": "Divergence-Figures.ipynb",
    "metrics_compared": len(results),
    "metrics_passed": sum(
        r["pass"] for r in results
    ),
    "absolute_tolerance": ABS_TOL,
    "maximum_absolute_error": max(
        r["absolute_error"] for r in results
    ),
    "stored_reference_shapes_match": True,
    "figures_generated": len(figures),
    "elapsed_seconds": time.monotonic() - start,
    "reference": "Stored notebook outputs",
    "uses_precomputed_cross_entropy": True,
    "raw_emg_training_completed": False,
    "full_paper_reproduction": False,
    "figure_pixel_equivalence_checked": False
}

(att / "summary.json").write_text(
    json.dumps(summary, indent=2)
)

print(json.dumps(summary, indent=2))

assert all(r["pass"] for r in results)

print("R05_NOTEBOOK_COMPONENT_SUCCESS")
