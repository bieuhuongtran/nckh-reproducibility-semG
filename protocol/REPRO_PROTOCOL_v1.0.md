# Computational Reproducibility Protocol v1.0

Protocol status: FROZEN BEFORE R11
Domain: Computational sEMG / neuromotor research artifacts

## 1. Study Design

This study evaluates computational reproducibility at multiple levels
rather than treating a repository as simply reproducible or
non-reproducible.

Evaluation pipeline:

L1 Code Identity
-> L2 Execution Environment
-> L3 Data and Model Provenance
-> L4 Experiment Execution
-> L5 Preservation and Verification
-> Final A/B/C/D executability classification

Numerical reproduction is evaluated separately from executability.

## 2. Cohorts

### Pilot cohort

R07-R10.

The pilot cohort was used to develop and refine:
- the five-layer audit;
- failure taxonomy;
- minimal-repair rules;
- execution-attempt logging;
- final A/B/C/D classification.

Pilot artifacts are retained in descriptive analyses but excluded from
the primary confirmatory analysis to reduce post-hoc methodological
bias.

### Validation cohort

R11 onward.

The protocol, failure taxonomy, decision rules, and primary outcomes
must not be changed based on validation-cohort results.

Any unavoidable amendment must be versioned, justified, and applied
consistently.

## 3. Unit of Analysis

Primary unit:
one computational research artifact associated with a scientific work.

Secondary units:
- workflow;
- benchmark;
- model;
- computational component.

A repository may therefore contain components with different
reproducibility outcomes.

## 4. Research Questions

RQ1:
To what extent can publicly available computational sEMG artifacts
execute using their documented code, data, and environment?

RQ2:
At which reproducibility layers and failure categories do initial
execution attempts most frequently fail?

RQ3:
To what extent can failed executions be restored through minimal
compatibility repair without changing scientific source code, data, or
model semantics?

RQ4:
Does successful computational execution imply reproduction of reported
numerical results?

RQ5:
Can different computational components within the same artifact exhibit
different reproducibility outcomes?

## 5. Hypotheses

H1:
Final executability after controlled minimal repair will be higher than
initial out-of-box executability.

H2:
Environment, dependency, and configuration problems will account for a
substantial proportion of initial execution blockers.

H3:
A non-zero and practically meaningful proportion of initially failed
artifacts can be recovered without modifying scientific source code or
scientific data.

H4:
Executability and numerical reproducibility are distinct outcomes;
successful execution will not always provide sufficient evidence for a
numerical reproduction claim.

H5:
For artifacts containing multiple scientific components, at least some
artifacts will exhibit component-level heterogeneity in reproducibility
status.

## 6. Inclusion Criteria

An artifact is eligible when all of the following apply:

1. It is associated with a peer-reviewed scientific publication or a
   clearly identifiable scientific research project.

2. sEMG, EMG, neuromotor interfacing, gesture recognition, or a directly
   related computational biosignal problem is a substantive part of the
   scientific contribution.

3. A publicly accessible computational artifact is available.

4. The artifact contains enough source code to identify at least one
   scientific execution path.

5. The repository can be linked with reasonable confidence to the
   corresponding scientific work.

6. The artifact has not already been included as another artifact in the
   study.

## 7. Exclusion Criteria

Exclude:

- forks or mirrors with no independent scientific contribution;
- third-party reimplementations when the original-author artifact is
  available;
- repositories containing only figures, documents, or processed results
  with no executable scientific path;
- purely hardware repositories with no computational experiment relevant
  to the study;
- artifacts unrelated to the defined biosignal scope;
- duplicate releases of the same artifact unless release comparison is
  explicitly studied.

Exclusion reasons must be recorded.

## 8. L1 — Code Identity

Record:

- repository URL;
- exact commit hash;
- branch;
- working-tree state;
- release/tag information;
- license;
- persistent identifier if available.

Statuses:

PRESENT
PARTIAL
ABSENT
UNKNOWN

UNKNOWN must never be silently converted to ABSENT.

## 9. L2 — Execution Environment

Record:

- documented language/runtime;
- exact runtime version;
- package/dependency specification;
- operating-system assumptions;
- accelerator/hardware assumptions;
- binary dependencies;
- containers/environment files;
- compatibility runtime when original runtime is unavailable.

A compatibility runtime must never be described as the documented
original environment.

## 10. L3 — Data and Model Provenance

Record:

- dataset source;
- repository data availability;
- dataset version/hash where possible;
- required preprocessing;
- train/validation/test definitions;
- pretrained-model provenance;
- model/configuration version;
- seeds;
- expected numerical references.

Data availability alone does not imply successful provenance
verification.

## 11. L4 — Experiment Execution

Execution proceeds through numbered attempts.

For each attempt record:

Attempt_ID
Command
Runtime
Input
Configuration
Outcome
Exit_Code

For failures additionally record:

Failed_Layer
Failure_Category
Failure_Subtype
Intervention
Source_Code_Changed
Environment_Spec_Changed
Data_Changed
Command_Changed
Notes

Raw execution logs are immutable.

Interpretation and corrections must be stored separately from raw logs.

## 12. Attempt Rules

A00 is the first meaningful scientific execution attempt using the
documented or closest preserved workflow.

Documentation inspection, downloads, environment inspection, and static
source inspection are not execution attempts.

A new attempt ID is created when a scientific execution is retried after
an intervention or materially changed execution command.

Manual interruption is recorded as:

INTERRUPTED

and must not be classified as artifact failure.

Harness errors occurring before artifact scientific code is reached are
recorded separately and must not be attributed to the artifact.

## 13. Failure Taxonomy

Primary categories:

DEPENDENCY
CONFIGURATION
DATA
MODEL
CODE
HARDWARE
DOCUMENTATION
NETWORK
OTHER

Examples of subtypes include:

PACKAGE_VERSION_INCOMPATIBILITY
MISSING_LEGACY_API
BINARY_RUNTIME_INCOMPATIBILITY
INTERNAL_API_SIGNATURE_MISMATCH
MISSING_DATA
MISSING_MODEL
DISK_SPACE_EXHAUSTED
GPU_REQUIRED
RESOURCE_REQUIREMENT
UNDOCUMENTED_CONFIGURATION
HARNESS_SETUP_ERROR

New subtypes may be added only under an existing primary category and
must be documented.

## 14. Minimal Repair Principle

The goal of repair is restoration of preserved scientific behavior, not
improvement of the method.

Allowed Class-B-compatible interventions include:

- dependency version pinning;
- environment compatibility adjustments;
- path corrections;
- command-line corrections;
- external compatibility shims restoring legacy runtime APIs;
- documented configuration arguments omitted by a stale wrapper;
- runtime-policy actions required to install documented dependencies.

All interventions must be explicit and logged.

The following are scientific modifications:

- changing model architecture;
- replacing the scientific algorithm;
- changing labels;
- modifying scientific data;
- changing train/test protocol;
- replacing missing experimental data with unrelated data;
- changing decision rules to improve accuracy;
- tuning hyperparameters for improved performance.

Scientific modifications prevent a strict Class-B repair claim.

## 15. Repair Stopping Rule

Stop repair when:

- the next intervention would materially modify scientific semantics;
- essential data/model artifacts are unavailable;
- proprietary or unavailable runtime requirements cannot reasonably be
  restored;
- documented hardware requirements exceed available study resources;
- continued intervention would become a reimplementation rather than
  artifact restoration.

Resource limitations are recorded as:

NOT_ATTEMPTED_RESOURCE_REQUIREMENT

rather than execution failure when the relevant scientific run was not
actually attempted.

## 16. Final Executability Classification

A/B/C/D summarizes final executability only.

It does not replace the five-layer assessment or numerical-result status.

### Class A — Out-of-box executable

The principal documented scientific workflow executes without
undocumented compatibility repair.

Normal documented installation is allowed.

No scientific source, model, or data changes are made.

### Class B — Executable after minimal non-scientific repair

The principal scientific workflow, or the principal scientifically
relevant preserved branch, executes after controlled compatibility
repair.

Repairs do not alter scientific source semantics, model semantics, or
scientific data.

The artifact may still have incomplete components, environment
preservation, or numerical-reference coverage.

### Class C — Partial scientific execution

Meaningful scientific components execute, but the principal target
workflow cannot be completed without scientific modification,
substitution, or unresolved missing components.

### Class D — No meaningful scientific execution

No meaningful scientific execution can be reached after reasonable
artifact-preserving attempts because essential code, data, models,
runtime requirements, or documentation are unavailable or irrecoverable.

## 17. Numerical Reproducibility Status

Numerical reproducibility is reported separately from A/B/C/D.

NR0 — NO_REFERENCE
No documented numerical target for the exact tested configuration.

NR1 — NOT_ATTEMPTED
A numerical comparison exists but could not reasonably be attempted.

NR2 — COMPARED_NOT_MATCHED
The reproduced value was compared against a target and fell outside the
predefined comparison criterion.

NR3 — NUMERICALLY_REPRODUCED
The reproduced value satisfies the predefined comparison criterion.

STRONG_AGREEMENT may additionally be reported descriptively when a
result is very close but no defensible formal tolerance existed before
execution.

## 18. Numerical Comparison Rules for Validation Cohort

Priority order:

1. Use the artifact's own published tolerance when one exists.

2. For deterministic reference tests with explicit numerical tolerance,
   use that preserved tolerance.

3. For reported classification metrics such as accuracy or F1 without a
   provided tolerance, use an absolute difference of <= 1.0 percentage
   point as the validation-cohort numerical reproduction criterion.

4. If the publication reports variability, a value falling within the
   reported uncertainty interval may also be reported separately.

Runtime and latency measurements are not treated as strict numerical
reproduction targets across different hardware unless the original
hardware is reproduced.

Pilot-cohort results must not be retroactively re-labelled as
tolerance-based NR3 results using this rule. Their observed differences
remain descriptive.

## 19. L5 — Preservation and Verification

Inspect:

- release tags;
- CI;
- automated tests;
- integration tests;
- environment lockfiles;
- containers;
- reproduction scripts;
- checkpoints/data hashes;
- seeds;
- DOI/persistent identifier;
- README reproduction instructions.

Presence of files named "test" does not automatically constitute an
automated test suite.

## 20. Primary Outcomes

For the validation cohort report:

1. Initial executability rate.
2. Final executability rate.
3. A/B/C/D distribution.
4. Failure-layer distribution.
5. Failure-category distribution.
6. Minimal-repair recovery rate.
7. Proportion requiring scientific source modification.
8. Numerical-reference availability rate.
9. Numerical reproduction rate among artifacts with eligible targets.
10. Component-level reproducibility heterogeneity rate.

## 21. Statistical Analysis

Primary analyses emphasize effect sizes, counts, proportions, and
confidence intervals rather than significance testing alone.

Report proportions with 95% confidence intervals.

Compare paired initial-versus-final executability using an exact paired
test when sample size permits.

Report failure categories as counts and percentages.

Repair recovery rate:

number of initially unsuccessful artifacts restored without scientific
modification
/
number of initially unsuccessful artifacts for which repair was
attempted

Numerical reproduction rate:

NR3
/
artifacts with an eligible numerical target actually compared

For artifacts containing multiple evaluated components, report whether
all components share the same final executability status.

Exploratory associations between preservation characteristics and
executability may be examined only when sample size is sufficient.

If sample size is small, effect sizes and exact confidence intervals take
priority over p-values.

## 22. Bias Control

R07-R10 are pilot artifacts.

Primary confirmatory statistics must be reported separately for the
validation cohort.

A secondary combined analysis may include all artifacts but must be
labelled exploratory/descriptive.

Artifact-selection criteria must not be changed based on whether a
repository appears easy or difficult to reproduce.

Failed artifacts must not be removed after execution.

Raw logs must never be altered.

Repair decisions and stopping decisions must be documented.

## 23. Evidence Preservation

For each artifact preserve:

metadata/<ID>/<ID>_RECORD.md
logs/<ID>/
metadata/<ID>/environment_snapshot/
external/<ID>/ when external compatibility material is used

Preserve:

- exact commands;
- exit codes;
- hashes;
- environment versions;
- interventions;
- numerical outputs;
- final classification.

Evidence must be committed to the study repository before environment
cleanup.

## 24. Reporting Principle

The following statements are distinct:

"The code is available."

"The artifact executes."

"The scientific workflow executes."

"The published numerical result is reproduced."

"The artifact is well preserved."

No one statement should be inferred automatically from another.
