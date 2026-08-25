# R01 Reproducibility Audit Record

## Identity

**R01**

**Paper:**  
Surface Electromyography-based Gesture Recognition by Multi-view Deep Learning

**Venue:**  
IEEE Transactions on Biomedical Engineering, 2019

**Artifact repository:**  
https://github.com/computer-animation-perception-group/sEMG-based-mvcnn

**Exact audited commit:**  
`60cd17b114951950e7a0909bc300c5f90e4964cc`

**Audit status:** CLOSED

---

## Five-Layer Assessment

| Layer | Status |
|---|---|
| L1 Code Identity | PRESENT |
| L2 Execution Environment | PARTIAL |
| L3 Data and Model Provenance | PARTIAL |
| L4 Experiment Execution | PARTIAL |
| L5 Preservation and Verification | PRESENT |

---

## L1 — Code Identity

Status: **PRESENT**

The public repository was successfully recovered and pinned to exact commit:

`60cd17b114951950e7a0909bc300c5f90e4964cc`

README and GPLv3 license are present.

The initial artifact working tree was clean.

No release tag was identified.

Prepared datasets and pretrained checkpoints are not stored directly in
the Git repository but are referenced through external Google Drive links.

---

## L2 — Execution Environment

Status: **PARTIAL**

The documented container image remains available:

`zjucapg/semg:latest`

Observed audit-time digest:

`sha256:cbe7f81348dcb6aa391fce7a7b236558db11afacdf1c3bdcd7ca05e90f04b4c9`

Recovered historical stack:

- Python 2.7.6
- NumPy 1.13.1
- SciPy 0.13.3
- MXNet 0.7.0
- CUDA 8.0
- cuDNN 5

The historical CPU software stack initializes successfully.

GPU allocation fails with:

`CUDA driver version is insufficient for CUDA runtime version`

The released principal workflow explicitly requires GPU execution.

Because the README references the mutable image tag `latest`, the exact
publication-time immutable container identity remains UNKNOWN.

---

## L3 — Data and Model Provenance

Status: **PARTIAL**

### Prepared features

The documented prepared NinaPro DB1 feature archive remains downloadable:

`ninapro-db1-var-raw-prepro-lowpass-win-20-stride-1.zip`

Observed size:

`16178426310 bytes`

HTTP byte-range retrieval was verified.

Archive inspection confirms the feature family required by the released
training pipeline, including:

- DWPT
- DWT
- MAV
- WL
- WAMP
- MAVSLPFRAMEWISE
- ARC
- MNF_MEDIAN_POWER
- PSR
- TDD_COR

Feature implementations and DB1 feature-generation code remain in the
released repository.

However, the active `feature_list` in the released
`NINAPRODB1-feature-extraction.py` is:

`['ssc', 'var']`

while the 10-feature configuration used by the training pipeline is present
only as a commented configuration.

This is recorded as:

`CONFIGURATION_DRIFT`

### Pretrained model

The documented NinaPro DB1 pretrained-model archive remains downloadable:

`ninapro-db1.zip`

Observed size:

`3907597280 bytes`

Archive inspection confirms:

- universal one-fold checkpoint
- subject-specific one-fold checkpoints
- `model-0028.params`
- `model-symbol.json`

The checkpoint family is:

`rawsemg_feature_multisource_multistream_sigimgv2`

which corresponds scientifically to the released principal multiview
training workflow.

### L3 conclusion

The core data/model artifacts remain recoverable, but exact ready-to-run
provenance is incomplete because of released preprocessing configuration
drift and undocumented runtime-path mapping.

---

## L4 — Experiment Execution

Status: **PARTIAL**

### Principal workflow

Principal scientific workflow:

NinaPro DB1 multi-view no-IMU experiment

Released training configuration includes:

- dataset: `ninapro-db1`
- feature name: `rawsemg_feature_multisource_multistream_sigimgv2`
- fusion type: `multi_no_imu`
- window: 20
- stride: 1
- 28 epochs
- universal model followed by 27 subject-specific folds
- GPU 0

### Attempt history

#### A00

Outcome: FAIL

Failure category: `DEPENDENCY`

Failure subtype:

`NVIDIA_DOCKER_COMMAND_UNAVAILABLE`

Exit code: 127

Exact README launcher fails because:

`nvidia-docker: command not found`

Scientific code was not reached.

#### A01

Outcome: FAIL

Failure category: `DOCUMENTATION`

Failure subtype:

`TEST_SCRIPT_PATH_MISMATCH`

Minimal repair:

`nvidia-docker -> docker`

README references the test script at the repository root, while the released
file is under `scripts/`.

#### A02

Outcome: FAIL

Failure category: `DOCUMENTATION`

Failure subtype:

`INVALID_DOCUMENTED_FUSION_ARGUMENT`

The README specifies:

`--fusion single`

but the released parser accepts only:

- `single_no_imu`
- `single_with_imu`
- `multi_no_imu`
- `multi_with_imu`

#### A03

Outcome: FAIL

Failure category: `CODE`

Failure subtype:

`INCOMPLETE_NINAPRO_DB1_TEST_CONFIGURATION`

After documentation-level repairs, the released script fails with:

`KeyError: 'num_gesture'`

The NinaPro DB1 test configuration omits:

- `num_gesture`
- `num_subject`
- `window`
- `stride`

The required values are independently recoverable from other released
repository components:

- num_gesture = 52
- num_subject = 27
- window = 20
- stride = 1

#### A04

Outcome: BLOCKED

Failure category: `DATA`

Failure subtype:

`DOCUMENTED_EXTERNAL_FEATURE_ARCHIVE_NOT_MATERIALIZED`

An external compatibility shim supplied the missing DB1 configuration without
modifying the artifact source tree.

The released workflow then progressed into the actual dataset loader and
attempted to read:

`/feature/000/001/000_001_000_dwpt.mat`

The prepared feature archive was not materialized locally.

This is classified as an audit provisioning blocker rather than artifact
loss because the required archive was independently verified as present and
downloadable.

---

## Model-to-Runtime Mapping Finding

The downloadable pretrained-model archive contains the scientific multiview
checkpoint family used by the principal workflow.

However, the released execution scripts expect checkpoints under a path of
the form:

`.cache/multi-no-imu-one-fold-intra-subject-flip-ninapro-db1-win-20-stride-1/...`

while the provided archive uses a different `params/` naming hierarchy.

The README does not document the required relocation or renaming operation.

Recorded failure subtype:

`PRETRAINED_MODEL_TO_RUNTIME_PATH_MAPPING_UNDOCUMENTED`

The pretrained model itself is not missing.

---

## Stopping Rule

No A05 was performed.

Advancing A04 would require materializing approximately:

- prepared features: ~15.07 GiB
- pretrained model archive: ~3.64 GiB

Total: ~18.7 GiB

Both external artifacts were already independently verified as recoverable.

An independent GPU probe had also already established that the released
MXNet/CUDA execution path cannot perform GPU computation in the current
audit environment.

Materializing and reorganizing approximately 18.7 GiB solely to advance
toward an already established GPU blocker was therefore not treated as a
proportionate additional artifact-preserving intervention.

CPU substitution was not performed because it would alter the documented
principal execution condition.

---

## Preservation

L5 status: **PRESENT**

Evidence commit:

`d57ac43deba66d6ecb8a5f3f4ea25b3e9a2cc953`

Raw attempt logs, diagnostics, compatibility shim, hashes, and layer findings
are preserved in `logs/R01/`.

The audited artifact source tree was not scientifically modified.

---

## Final Executability Classification

**C**

Meaningful partial execution was achieved after bounded non-scientific
repairs.

The released workflow progressed through:

- historical environment startup
- artifact import
- argument parsing
- repaired DB1 configuration
- evaluation setup
- dataset-loader invocation

The principal scientific experiment did not complete.

Completion would require additional provisioning/runtime resolution beyond
the executions completed during this audit.

---

## Numerical Reproduction Status

**NR1 — NOT_ATTEMPTED**

No completed scientific prediction/evaluation result was produced.

Therefore no reported numerical result was compared and no claim of
numerical reproduction is made.

---

## Final Summary

R01 preserves substantial reproducibility assets:

- exact source repository
- historical Docker environment
- feature-generation implementation
- prepared NinaPro DB1 features
- pretrained multiview checkpoints

However, execution is impeded by multiple layers of degradation:

1. obsolete documented launcher;
2. incorrect README test-script path;
3. invalid documented fusion argument;
4. incomplete NinaPro DB1 test configuration;
5. undocumented checkpoint-to-runtime path mapping;
6. incompatible historical GPU execution environment.

Final classification:

**Executability: C**

**Numerical status: NR1 — NOT_ATTEMPTED**

R01_status: CLOSED
