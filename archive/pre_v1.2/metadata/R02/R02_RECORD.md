# R02 Reproducibility Audit Record

## Status

CLOSED

## Artifact Identity

Paper:
Domain Adaption for sEMG-based Gesture Recognition with Recurrent Neural Networks

Venue:
IJCNN 2019

Repository:
https://github.com/ketyi/2SRNN.git

Audited branch:
master

Audited commit:
bef986f47f92b7202967e3bf779905839ea52a24

Author-identified publication-results commit:
9df4c7416e6d3c67be550ba244bdcda343b0617b

Principal workflow selected for audit:
model-dbb.py

Selection basis:
The released active code invokes the two-stage DBB workflow with
both pre-training and fine-tuning scenarios.

The repository does not provide a documented executable CLI command.

---

## Five-Layer Audit

### L1_CODE_IDENTITY

Status:
PRESENT

The exact Git artifact was identifiable.

The audited HEAD is:

bef986f47f92b7202967e3bf779905839ea52a24

The repository history contains an author-identified
publication-results commit:

9df4c7416e6d3c67be550ba244bdcda343b0617b

No Python source files changed between the publication-results
commit and the audited HEAD.

---

### L2_EXECUTION_ENVIRONMENT

Status:
PARTIAL

No exact released environment specification was found.

Absent:
- requirements.txt
- environment.yml
- Dockerfile
- pinned TensorFlow version
- pinned Keras version
- pinned CUDA version
- pinned cuDNN version

Historical evidence indicates:
- Python 3
- Python 3.6-era Colab runtime
- TensorFlow 1.x-era APIs
- standalone Keras
- tf.contrib
- multi_gpu_model
- fit_generator
- val_acc

A historically plausible compatibility environment was constructed
for execution probing:

Python 3.6.8
TensorFlow 1.13.1
Keras 2.2.4
NumPy 1.16.4
SciPy 1.2.1
Matplotlib 2.2.5
h5py 2.10.0

This environment is an audit compatibility hypothesis and is NOT
claimed to be the exact publication environment.

---

### L3_DATA_MODEL_PROVENANCE

Status:
PARTIAL

Principal dataset:
CapgMyo DB-b / DBB prepared data

The released code identifies 20 prepared archive URLs following:

http://zju-capg.org/myo/data/dbb-preprocessed-NNN.zip

Current audit result:
- zju-capg.org DNS resolution failed
- all 20 archive probes failed
- HTTP status 000
- no released prepared archive could be recovered

Scientific data contained in repository:
ABSENT

Pretrained checkpoints contained in repository:
ABSENT

The source preserves:
- prepared-data URL pattern
- .mat to .npy conversion logic
- NNN-NNN-NNN.npy runtime file organization
- DBB-specific normalization constants
- Stage-1 checkpoint creation logic
- Stage-1 to Stage-2 checkpoint linkage

Stage 2 does not require an independently released pretrained model
when the complete workflow is executed because Stage 1 is designed
to generate the checkpoint used by Stage 2.

However, the required prepared DBB scientific data could not be
recovered.

---

### L4_EXPERIMENT_EXECUTION

Status:
PARTIAL

#### A00

Command:
python model-dbb.py

Outcome:
FAILED_BEFORE_SCIENTIFIC_EXECUTION

Failure:
L2 / DEPENDENCY /
MISSING_TENSORFLOW_ON_AUDIT_HOST

---

#### A01

Intervention:
Compatibility environment reconstruction

Outcome:
FAILED_BEFORE_SCIENTIFIC_EXECUTION

Failure:
L4 / CODE /
UNGUARDED_SSH_CONNECTION_ENV_LOOKUP

Observed:
KeyError: 'SSH_CONNECTION'

---

#### A02

Intervention:
Provide SSH_CONNECTION="" externally

Outcome:
FAILED_DURING_MODEL_INITIALIZATION

Failure:
L4 / HARDWARE /
MULTI_GPU_REQUIRED_NO_GPU_AVAILABLE

Direct diagnostic showed:

multi_gpu_model(...)
requires at least 2 GPUs

while:

gpus=0

The released source has no CPU/single-device fallback.

---

#### A03

Intervention:
External single-device compatibility shim

Outcome:
FAILED_DURING_EXPERIMENT_SETUP

Failure:
L4 / CONFIGURATION /
HARDCODED_MACHINE_SPECIFIC_BASE_PATH

Observed:
PermissionError for:

/home/istvan/capgMyo/

---

#### A04

Intervention:
External runtime baseDrive redirect plus previous compatibility
repairs

Original artifact repository modified:
NO

Outcome:
FAILED_DURING_TRAINING_DATA_LOADING

Failure:
L3 / DATA /
REQUIRED_PREPARED_DBB_DATA_UNAVAILABLE

Execution reached:
- TensorFlow/Keras initialization
- model construction
- model compilation
- experiment-directory setup
- fit_generator(...)
- Epoch 1/100
- scientific data-generator entry

Observed missing file:

data/dbb/013-006-007.npy

No successful training batch was produced.

Not reached:
- optimizer update
- completed pre-training
- Stage-1 checkpoint generation
- Stage-2 fine-tuning
- evaluation
- reported-result comparison

No further attempt was performed because continuing would require
obtaining or substituting scientific data rather than applying a
bounded non-scientific repair.

---

### L5_PRESERVATION_VERIFICATION

Status:
PRESENT

Audited Git working tree:
CLEAN

git fsck:
No reported errors

Remote repository:
Reachable during audit

Remote HEAD:
bef986f47f92b7202967e3bf779905839ea52a24

Remote master:
bef986f47f92b7202967e3bf779905839ea52a24

The remotely preserved code state therefore matched the exact
artifact commit audited locally.

Compatibility shims and runtime transformations were stored outside
the artifact repository.

---

## Final Executability Classification

C

Rationale:

Meaningful partial execution was achieved after bounded compatibility
repair.

The released scientific model could be constructed and compiled, and
the principal workflow entered the training loop and scientific data
generator.

However, the principal experiment could not be completed because the
required prepared DBB scientific data were not preserved in the
repository and the released external data host was unavailable.

Completing the workflow would require recovery or substitution of
scientific data.

Therefore the artifact does not satisfy A or B, but meaningful
scientific execution beyond initialization was achieved, supporting
classification C rather than D.

---

## Numerical Reproduction Classification

NR1 — NOT_ATTEMPTED

No completed training or evaluation run was obtained.

Therefore no valid comparison with the paper's reported numerical
results was performed.

This is distinct from NR2:

NR2 would require an actual reported-result comparison that failed
to match.

No such comparison occurred for R02.

---

## Final Summary

L1_CODE_IDENTITY = PRESENT
L2_EXECUTION_ENVIRONMENT = PARTIAL
L3_DATA_MODEL_PROVENANCE = PARTIAL
L4_EXPERIMENT_EXECUTION = PARTIAL
L5_PRESERVATION_VERIFICATION = PRESENT

EXECUTABILITY = C
NUMERICAL_REPRODUCTION = NR1

R02_STATUS = CLOSED
