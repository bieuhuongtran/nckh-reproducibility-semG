# R12 Reproducibility Record

## Artifact

- ID: R12
- Repository: yudeshui/sEMG-based-temporal-relationship-learning
- Target: attention-cnn-rnn-for-sEMG-based-gesture-recognition
- Exact commit: 1ae16257d5c188ee06a1fa3bb41129c3d7465464
- Paper: A novel attention-based hybrid CNN-RNN architecture for sEMG-based gesture recognition (2018)

## L1 — Code Identity

Status: PRESENT

- Repository reachable.
- Exact commit identified.
- Working tree clean at initial audit.
- Paper-to-artifact mapping identified.
- README present.
- GPL v3 declared in README.
- No standalone license file identified.
- No dataset files preserved in repository.
- No pretrained model checkpoints preserved in repository.

## L2 — Execution Environment

Status: PARTIAL

Documented first-paper image:

- zjucapg/semg:latest
- Current digest:
  sha256:cbe7f81348dcb6aa391fce7a7b236558db11afacdf1c3bdcd7ca05e90f04b4c9

Recovered historical stack includes:

- Python 2.7.6
- CUDA 8.0
- cuDNN 5
- MXNet 0.7.0
- NumPy 1.13.1
- SciPy 0.13.3

The documented image remains pullable and usable for CPU execution.

GPU allocation fails with CUDA driver/runtime incompatibility on the present host.

The README references the legacy nvidia-docker launcher, which is unavailable.

Because the README uses a mutable `latest` tag, exact publication-time immutable environment identity remains UNKNOWN.

## L3 — Data and Model Provenance

Status: PARTIAL

The first-paper workflow uses NinaPro DB1.

Official NinaPro provenance survives:

- README official source redirects to an archived Idiap page.
- HTTP probe completed successfully.

Historical prepared bundle:

- http://zju-capg.org/myo/data/ninapro-db1.zip
- Current result: DNS resolution failure
- curl exit code: 6

The experiment requires seven precomputed feature representations:

- mav
- wl
- wamp
- arc
- mnf_MEDIAN_POWER
- psr
- mavslpphinyomark

These feature files are consumed directly by the released loader.

No corresponding processed feature files are preserved in the repository.

No executable transformation pipeline generating these seven required feature files was identified in the released artifact.

The README documents the segmented NinaPro trial layout but no procedure for reconstructing the exact required processed feature representation was identified.

The documented test workflow also requires subject-specific model-0028.params checkpoints, which are not preserved in the repository.

Exact experiment-input recovery is therefore incomplete.

## L4 — Experiment Execution

Status: PARTIAL

### A00 — Documented workflow

Command used the documented legacy nvidia-docker launcher.

Outcome: FAIL

- Exit code: 127
- Failed layer: L2_EXECUTION_ENVIRONMENT
- Category: DEPENDENCY
- Subtype: LEGACY_NVIDIA_DOCKER_COMMAND_UNAVAILABLE
- Scientific code reached: NO

### A01 — Minimal launcher repair

Intervention:

- nvidia-docker -> docker

No source, data, model, or scientific parameter changes.

Outcome: FAIL

Observed:

- python: can't open file 'scripts/test.py'
- Exit code: 2

README documents:

- scripts/test.py

Repository contains:

- script/test.py

Failure:

- Layer: L4_EXPERIMENT_EXECUTION
- Category: DOCUMENTATION
- Subtype: DOCUMENTED_SCRIPT_PATH_MISMATCH
- Scientific code reached: NO

### A02 — Minimal documented path repair

Intervention:

- scripts/test.py -> script/test.py

No source, data, model, environment specification, or scientific parameter changes.

Outcome: FAIL

Observed:

- ImportError: No module named sigr.evaluation_cnnrnn_feature_att_loss
- Exit code: 1

A subsequent import diagnostic showed that importing the root `sigr`
package itself also fails under the documented Python 2 environment.

Scientific script reached: YES
Data loading reached: NO
Model loading reached: NO
Inference reached: NO

Diagnostics established:

- sigr/evaluation_cnnrnn_feature_att_loss.py exists
- sigr/__init__.py is absent
- sigr/constant.py is absent
- sigr/utils.py is absent
- Context implementation was not identified
- package-level ROOT implementation was not identified
- no root sigr .pyc files are preserved
- no relevant shared package implementation was found inside the Docker image
- the Docker image /code directory is empty before mounting the artifact

Failure:

- Layer: L4_EXPERIMENT_EXECUTION
- Category: CODE
- Subtype: MISSING_RELEASED_SHARED_PACKAGE_COMPONENTS

No A03 was attempted.

Reconstructing missing shared package infrastructure would require recreating released source behavior and exceeds the study's minimal non-scientific repair boundary.

## Final Assessment

- L1_CODE_IDENTITY: PRESENT
- L2_EXECUTION_ENVIRONMENT: PARTIAL
- L3_DATA_MODEL_PROVENANCE: PARTIAL
- L4_EXPERIMENT_EXECUTION: PARTIAL
- L5_PRESERVATION_VERIFICATION: PRESENT

Final executability: D

Rationale:

No meaningful scientific execution was achieved after reasonable artifact-preserving attempts. Execution reached the released Python test script but stopped during package import before data loading, model loading, or inference.

Numerical reproduction status:

NR1_NOT_ATTEMPTED

No paper-reported numerical result was compared because the documented evaluation workflow could not reach scientific execution.

## Key Preservation Finding

The repository and its historical Docker environment survive, but survival of those two components is insufficient for present-day executability. The released first-paper workflow additionally depends on missing shared Python package components, unavailable historical prepared-data infrastructure, unrecovered processed feature representations, and absent model checkpoints.


R12_status: CLOSED
