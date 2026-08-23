# R10 Reproducibility Record

## Artifact

Artifact_ID: R10
Name: HDC-EMG
Repository: https://github.com/abbas-rahimi/HDC-EMG
Commit: 0b51ae2d67f4502319b0593a870ced3e0937b550
Branch: master

## L1 — Code Identity

Repository_available: PRESENT
Exact_commit_identified: PRESENT
Working_tree_clean: PRESENT
License_available: PRESENT
Release_tags: ABSENT
Persistent_identifier: UNKNOWN

L1_result: PRESENT

## L2 — Execution Environment

Documented_runtime: MATLAB
Exact_MATLAB_version_pinned: ABSENT

Bundled_LIBSVM_version: 3.21
Bundled_SVM_train_binary: svmtrain.mexa64
Bundled_SVM_predict_binary: svmpredict.mexa64
Bundled_MEX_architecture: Linux_x86_64

Host_MATLAB: NOT_FOUND
Host_GNU_Octave: 8.4.0
GNU_Octave_support_documented: ABSENT

Bundled_MEX_missing_runtime_libraries:
- libmx.so
- libmex.so
- libmat.so

Scientific_execution_attempted: NO
Failure_recorded: NO

L2_documentation_result: PARTIAL

## L3 — Data and Model Provenance

Repository_dataset: PRESENT
Dataset_file: dataset.mat
Dataset_SHA256:
f4512bf0b85ba6b8b6a192127b6c3ad24d897fc332333b249e259ecff3882b94

Dataset_subjects: 5
Channels_per_subject: 4

Subject_1_samples: 148831
Subject_2_samples: 139135
Subject_3_samples: 137573
Subject_4_samples: 134335
Subject_5_samples: 98130

Labels_present: YES

HDC_core_source: ICRC.m
Paper_figure_driver: generatePaperFigures.m

HDC_core_separable_from_SVM_by_source_inspection: YES

SVM_baseline_dependency:
LIBSVM 3.21 bundled as MATLAB MEX binaries

L3_result: PRESENT

## ICRC function visibility verification

ICRC_export_mechanism: assignin_to_base_workspace

Before_ICRC:
initItemMemories: ABSENT
downSampling: ABSENT
genTrainData: ABSENT
hdctrain: ABSENT
hdcpredict: ABSENT

After_ICRC:
initItemMemories: PRESENT
downSampling: PRESENT
genTrainData: PRESENT
hdctrain: PRESENT
hdcpredict: PRESENT

Octave_function_visibility: PASS
Source_repair_required: NO
Scientific_execution_attempted: NO

## R10-A01 — HDC end-to-end smoke

Runtime: GNU Octave 8.4.0
Subject: 1
Downsample_rate: 50
D: 10000
N: 1

Downsampled_samples: 2977
Training_samples: 742

Training_status: COMPLETED
Prediction_status: NOT_COMPLETED

Outcome: NONZERO_TERMINATION_UNATTRIBUTED
Exit_Code: 1

Fatal_error_in_log: NOT_IDENTIFIED
Artifact_failure_recorded: NO

Source_Code_Changed: NO
Data_Changed: YES_FOR_SMOKE_CONFIGURATION

## R10-A01 — HDC end-to-end smoke

Runtime: GNU Octave 8.4.0
Subject: 1
Downsample_rate: 50
D: 10000
N: 1

Downsampled_samples: 2977
Training_samples: 742

Training_status: COMPLETED
Prediction_status: NOT_COMPLETED

Outcome: NONZERO_TERMINATION_UNATTRIBUTED
Exit_Code: 1

Fatal_error_in_log: NOT_IDENTIFIED
Artifact_failure_recorded: NO

Source_Code_Changed: NO
Data_Changed: YES_FOR_SMOKE_CONFIGURATION

## R10-A02 — Tiny end-to-end HDC compatibility run

Runtime: GNU Octave 8.4.0
Dataset: dataset.mat
Subject: 1

Configuration:
downSampRate: 500
learningFrac: 0.25
D: 10000
N: 1
percision: 1
cuttingAngle: 0.9

Test_samples: 298
Training_samples: 74

Training_time_sec: 0.283731
Prediction_time_sec: 1.416737

Accuracy_excluding_transitions: 0.956375838926
HDC_accuracy: 0.956375838926

Outcome: PASS
Exit_Code: 0

Interpretation:
The HDC scientific core executed end-to-end on real repository data
under GNU Octave without source-code modification.

This is a compatibility/executability smoke run and is not a
reproduction of Figure 5 because the downsampling rate was changed
from the paper-driver configuration.

Source_Code_Changed: NO
Original_Data_File_Changed: NO
Scientific_Configuration_Changed: YES_FOR_SMOKE_TEST

## R10-A03 — Exact Figure-5 HDC configuration, Subject 1

Configuration:
learningFrac: 0.25
downSampRate: 1
D: 10000
N: 1
percision: 1
cuttingAngle: 0.9

Training_status: COMPLETED
Prediction_status: INTERRUPTED

Outcome: INTERRUPTED
Termination: USER_INTERRUPT
Exit_Code: 1

Artifact_failure_recorded: NO

Notes:
The exact HDC configuration reached successful class-model construction.
Execution was manually interrupted during the long hdcpredict stage.
No fatal runtime or compatibility error was observed before interruption.

Source_Code_Changed: NO
Data_Changed: NO

## R10-A04 — Exact Figure-5 HDC configuration, Subject 1

Runtime: GNU Octave 8.4.0
Dataset: dataset.mat
Subject: 1

Configuration:
learningFrac: 0.25
downSampRate: 1
D: 10000
N: 1
percision: 1
cuttingAngle: 0.9

NUMPAT:
6 2 1 171 1

Training_time_sec: 109.369661
Prediction_time_sec: 727.804075

Accuracy_excluding_transitions: 0.971128326760
HDC_accuracy: 0.971128326760
HDC_accuracy_percent: 97.112832676

Outcome: PASS
Exit_Code: 0

Interpretation:
The exact HDC configuration used by the Figure-5 driver executed
successfully for Subject 1 on the repository dataset.

This establishes exact-configuration numerical execution for one of
the five subjects. It does not yet reproduce the paper's reported
five-subject mean of 90.8 percent.

Source_Code_Changed: NO
Data_Changed: NO
Scientific_Configuration_Changed: NO

Note:
The internal runner marker reports R10_A03_RESULT=PASS because the
A04 wrapper reused run_a03.m. The formal attempt identifier is R10-A04.

## R10-A05 — Exact Figure-5 HDC, all five subjects

Runtime: GNU Octave 8.4.0
Dataset: dataset.mat

Configuration:
learningFrac: 0.25
downSampRate: 1
D: 10000
N: 1
percision: 1
cuttingAngle: 0.9

Subject_1_accuracy_percent: 97.112832676
Subject_2_accuracy_percent: 89.554030258
Subject_3_accuracy_percent: 96.559644698
Subject_4_accuracy_percent: 83.115345963
Subject_5_accuracy_percent: 89.110363803

Mean_HDC_accuracy_percent: 91.090443480

Paper_reported_HDC_mean_percent: 90.8
Absolute_difference_percentage_points: 0.290443480
Relative_difference_percent: 0.319871674

Outcome: PASS

Numerical_comparison:
STRONG_AGREEMENT_WITH_PUBLISHED_MEAN

Interpretation:
The exact Figure-5 HDC configuration executed successfully for all five
subjects using the repository dataset.

The reproduced five-subject mean was 91.090443480 percent, compared
with the paper-reported mean of 90.8 percent.

Because the artifact contains random hypervector generation and no
predefined numerical reproduction tolerance has yet been established,
this result is recorded as strong numerical agreement rather than a
tolerance-based reproduction claim at this stage.

Source_Code_Changed: NO
Data_Changed: NO
Scientific_Configuration_Changed: NO

## Randomness and determinism

Hypervector_initialization_random: YES
Hypervector_initialization_seeded: YES
Initialization_seed: 1

initItemMemories_behavior:
rng('default')
rng(1)
followed by genRandomHV and randperm operations.

Training_subset_randomized: YES
Training_subset_seeded: YES
Training_seed: 1

Within_runtime_determinism: EXPECTED
Cross_runtime_bitwise_determinism: NOT_GUARANTEED

Interpretation:
The artifact explicitly preserves random seeds for both item-memory
initialization and training-data selection.

Therefore the small numerical difference between the reproduced
five-subject HDC mean (91.090443480 percent) and the paper-reported
mean (90.8 percent) cannot be attributed simply to an undocumented
random seed.

Possible remaining sources include MATLAB-versus-Octave numerical or
random-number implementation differences and historical runtime
differences.

## Randomness and determinism

Hypervector_initialization_random: YES
Hypervector_initialization_seeded: YES
Initialization_seed: 1

initItemMemories_behavior:
rng('default')
rng(1)
followed by genRandomHV and randperm operations.

Training_subset_randomized: YES
Training_subset_seeded: YES
Training_seed: 1

Within_runtime_determinism: EXPECTED
Cross_runtime_bitwise_determinism: NOT_GUARANTEED

Interpretation:
The artifact explicitly preserves random seeds for both item-memory
initialization and training-data selection.

Therefore the small numerical difference between the reproduced
five-subject HDC mean (91.090443480 percent) and the paper-reported
mean (90.8 percent) cannot be attributed simply to an undocumented
random seed.

Possible remaining sources include MATLAB-versus-Octave numerical or
random-number implementation differences and historical runtime
differences.

## R10-A06 — Bundled LIBSVM smoke attempt

Outcome: HARNESS_SETUP_ERROR
Exit_Code: 1

Scientific_execution_reached: NO
Artifact_failure_recorded: NO

Reason:
The reproduction runner
~/nckh_reproducibility/external/R10/run_a06.m
did not exist, so Octave failed before any artifact code or bundled
LIBSVM binary was exercised.

Source_Code_Changed: NO
Data_Changed: NO

## R10-A07 — Bundled LIBSVM MEX smoke

Runtime: GNU Octave 8.4.0

Bundled_files:
svmtrain.mexa64
svmpredict.mexa64

Bundled_LIBSVM_version: 3.21

Observed:
svmtrain_exist: 0
svmpredict_exist: 0
svmtrain_path: EMPTY
svmpredict_path: EMPTY

Outcome: FAIL
Exit_Code: 2

Failed_Layer: L2_EXECUTION_ENVIRONMENT
Failure_Category: DEPENDENCY
Failure_Subtype: MATLAB_MEX_BINARY_NOT_LOADABLE_BY_OCTAVE

Root_Cause:
The artifact provides MATLAB Linux x86-64 MEX binaries. GNU Octave
8.4.0 does not expose the bundled .mexa64 files as callable svmtrain
and svmpredict functions.

The Octave diagnostic suggested loading its statistics package, but
that package provides a different runtime implementation and therefore
was not substituted during this exact-artifact attempt.

Source_Code_Changed: NO
Data_Changed: NO
Scientific_execution_reached: NO

## MATLAB MEX compatibility confirmation

Bundled_SVM_files_present: YES
svmtrain_binary_format: ELF_64_x86_64
svmpredict_binary_format: ELF_64_x86_64

Octave_mex_extension: mex

Literal_svmtrain_mexa64_file_visible: YES
Callable_svmtrain_under_Octave: NO

Missing_MATLAB_runtime_libraries:
- libmx.so
- libmex.so
- libmat.so

Interpretation:
The repository preserves the LIBSVM 3.21 binaries, but those binaries
are tied to the MATLAB MEX runtime.

The GNU Octave compatibility runtime can see the .mexa64 files as
ordinary files but does not expose them as callable svmtrain and
svmpredict functions. The binaries also depend on MATLAB runtime
libraries that are not present on the host.

R10_A07_failure_confirmed: YES
Failure_Category: DEPENDENCY
Failure_Subtype: MATLAB_SPECIFIC_MEX_RUNTIME_INCOMPATIBILITY

## L5 — Preservation and Verification

Release_tags: ABSENT
CI_configuration: ABSENT
Automated_test_suite: ABSENT

Figure_reproduction_driver: PRESENT
Figure_reproduction_driver_file: generatePaperFigures.m

README_reproduction_guidance: PARTIAL

README_documents:
- MATLAB implementation
- dataset.mat
- generatePaperFigures.m for Figures 5,7,8,9,10
- LIBSVM v3.21 bundled MEX binaries

Exact_MATLAB_version_pin: ABSENT
Environment_lockfile: ABSENT
Dependency_lockfile: ABSENT

Persistent_identifier_in_repository: NOT_IDENTIFIED
DOI_in_repository: NOT_IDENTIFIED

Interpretation:
The repository provides an explicit paper-figure generation script and
documents the bundled dataset and LIBSVM version, but does not preserve
an exact MATLAB runtime, automated CI, automated tests, or a complete
machine-readable execution environment.

L5_result: PARTIAL

# Final Five-Layer Assessment

## L1 — Code Identity

Repository_available: PRESENT
Exact_commit_identified: PRESENT
Commit: 0b51ae2d67f4502319b0593a870ced3e0937b550
Working_tree_clean: PRESENT
License_available: PRESENT
Release_tags: ABSENT

L1_result: PRESENT

## L2 — Execution Environment

Documented_runtime: MATLAB
Exact_MATLAB_version_pin: ABSENT
GNU_Octave_support_documented: ABSENT

Compatibility_runtime:
GNU Octave 8.4.0

Bundled_LIBSVM_version: 3.21

Bundled_MATLAB_MEX:
- svmtrain.mexa64
- svmpredict.mexa64

MATLAB_runtime_available_on_host: NO

Bundled_MEX_callable_under_Octave: NO

Missing_MATLAB_runtime_libraries:
- libmx.so
- libmex.so
- libmat.so

L2_result: PARTIAL

## L3 — Data and Model Provenance

Repository_dataset: PRESENT
Dataset_file: dataset.mat

Dataset_SHA256:
f4512bf0b85ba6b8b6a192127b6c3ad24d897fc332333b249e259ecff3882b94

Subjects: 5
Channels_per_subject: 4

HDC_source: ICRC.m
Paper_figure_driver: generatePaperFigures.m

Random_seed_preserved: YES
Initialization_seed: 1
Training_selection_seed: 1

L3_result: PRESENT

## L4 — Experiment Execution

HDC_core_end_to_end: PASS
Exact_Figure5_HDC_all_subjects: PASS

Subject_1_accuracy_percent: 97.112832676
Subject_2_accuracy_percent: 89.554030258
Subject_3_accuracy_percent: 96.559644698
Subject_4_accuracy_percent: 83.115345963
Subject_5_accuracy_percent: 89.110363803

Reproduced_HDC_mean_percent: 91.090443480
Paper_reported_HDC_mean_percent: 90.8
Absolute_difference_percentage_points: 0.290443480

Numerical_agreement: STRONG

Bundled_SVM_baseline_execution: FAIL
SVM_failure_category: DEPENDENCY
SVM_failure_subtype: MATLAB_SPECIFIC_MEX_RUNTIME_INCOMPATIBILITY

Source_Code_Changed: NO
Dataset_Changed: NO
Exact_HDC_scientific_configuration_changed: NO

Interpretation:
The HDC branch of the Figure-5 experiment was executed successfully
for all five subjects using the repository dataset and the parameters
provided by the artifact.

The observed five-subject HDC mean of 91.090443480 percent is in strong
numerical agreement with the paper-reported value of 90.8 percent.

The complete Figure-5 comparison could not be executed unchanged under
GNU Octave because the artifact preserves the SVM baseline only as
MATLAB-specific LIBSVM MEX binaries.

L4_result: PARTIAL_WITH_STRONG_NUMERICAL_REPRODUCTION_OF_HDC_BRANCH

## L5 — Preservation and Verification

Release_tags: ABSENT
CI_configuration: ABSENT
Automated_test_suite: ABSENT

Figure_reproduction_driver: PRESENT
README_reproduction_guidance: PARTIAL

Exact_environment_preservation: ABSENT
Persistent_identifier_in_repository: NOT_IDENTIFIED

L5_result: PARTIAL

# Final Reproducibility Classification

Artifact_ID: R10
Artifact: HDC-EMG

Final_Class: B

Classification_basis:
The main HDC scientific branch can be executed end-to-end on real
repository data using the exact Figure-5 configuration, and the
resulting five-subject mean shows strong numerical agreement with the
published value.

However, the original MATLAB environment is not preserved, GNU Octave
is an undocumented compatibility runtime, and the bundled LIBSVM
baseline cannot be executed unchanged because it depends on
MATLAB-specific MEX binaries and MATLAB runtime libraries.

Therefore the artifact demonstrates strong partial numerical
reproducibility but not complete out-of-the-box reproduction of the
entire Figure-5 experiment.

Source_Code_Changed: NO
Data_Changed: NO
HDC_Numerical_Reproduction: STRONG
Complete_Figure5_Reproduction: NO
Final_Class: B
