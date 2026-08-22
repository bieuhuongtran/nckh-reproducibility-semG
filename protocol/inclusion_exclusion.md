# Study Scope

## Domain

Machine-learning-based surface electromyography (sEMG)
gesture and movement recognition.

## Primary Tasks

The study focuses on publicly released research artifacts involving:

- Hand gesture classification
- Hand grasp classification
- Cross-user sEMG recognition
- Cross-session sEMG recognition
- Domain adaptation for sEMG
- Long-term sEMG recognition
- Generic / subject-independent sEMG decoding

## Primary Machine-Learning Framework

Python-based deep-learning implementations are prioritized.

PyTorch-based implementations are preferred when available.

Other Python deep-learning frameworks may be included only when
the associated artifact is particularly relevant to the study and
its software environment can be investigated consistently.

## Primary Datasets

Priority is given to studies using public sEMG datasets, including:

- NinaPro
- CapgMyo
- LongTermEMG-related datasets
- emg2pose
- public Meta sEMG datasets
- other publicly accessible sEMG datasets with identifiable
  training or evaluation protocols

## Publication Period

2019-2025.

The period intentionally includes both older and recent artifacts
to support analysis of temporal software and environment drift.

---

# Inclusion Criteria

An artifact is included if it satisfies the following criteria:

I1. The associated work is a peer-reviewed conference or journal paper.

I2. A public source-code repository is associated with the research work.

I3. The repository contains identifiable training, evaluation,
preprocessing, or inference code.

I4. The study addresses machine-learning-based sEMG gesture,
movement, grasp, cross-user, or cross-session recognition.

I5. The required dataset is publicly accessible, or a sufficiently
small public subset is available for executability testing.

I6. The repository can be legally accessed and inspected.

I7. The artifact contains enough information to identify at least
one experimental execution path.

---

# Exclusion Criteria

An artifact is excluded if:

E1. The source-code repository is unavailable.

E2. Only an unofficial third-party implementation is available.

E3. The core experiment depends on inaccessible proprietary data
and no public test subset is available.

E4. No identifiable experiment corresponds to the associated paper.

E5. The artifact consists only of model descriptions or pseudocode
without executable research software.

E6. Basic execution cannot reasonably be attempted under the
computational resources available to this study.

E7. The artifact is primarily unrelated to sEMG-based machine learning.
