# R09 Reproducibility Record

## Artifact

Artifact_ID: R09
Name: BioPatRec
Repository: https://github.com/biopatrec/biopatrec
Commit: 0eb224645e5815033d983988b1dca156d0c42e8f
Branch: master

## L1 — Code Identity

Repository_available: PRESENT
Exact_commit_identified: PRESENT
Working_tree_clean: PRESENT
License_available: PRESENT
Release_tags: PRESENT
Release_tags_identified: v1.0,v2.0,v3.0,v4.0,v5.0
Persistent_identifier: UNKNOWN

L1_result: PRESENT

## L2 — Runtime Availability

Host_OS: Ubuntu Linux x86_64
MATLAB_runtime_on_host: ABSENT
GNU_Octave_runtime_on_host: ABSENT

Execution_attempted: NO
Failure_recorded: NO

Interpretation:
No MATLAB-compatible runtime is currently installed on the reproduction host. This is a host-state observation, not an artifact execution failure.

## L2 — Compatibility Runtime Assessment

Documented_runtime: MATLAB
Exact_MATLAB_version_pinned: ABSENT
GNU_Octave_support_documented: ABSENT

Compatibility_runtime_tested: GNU Octave 8.4.0
Octave_signal_package: PRESENT
Octave_statistics_package: PRESENT

butter: PRESENT
filtfilt: PRESENT
svmtrain: PRESENT
classify: ABSENT
svmclassify: ABSENT

Compatibility_result: PARTIAL

Interpretation:
GNU Octave can provide parts of the offline signal-processing stack, but it is not a complete drop-in replacement for the MATLAB APIs used by all BioPatRec classifier paths.

Scientific_execution_attempted: NO
Failure_recorded: NO
Source_Code_Changed: NO

## L3/L4 — KNN Path Completeness

OfflinePatRecTraining_KNN_reference: PRESENT
EvaluateKNN_implementation: ABSENT

EvaluateKNN_reference_HEAD: PRESENT
EvaluateKNN_reference_v2.0: PRESENT
EvaluateKNN_reference_v5.0: PRESENT
EvaluateKNN_definition_identified: ABSENT

Bundled_NetLab_knn: PRESENT
Bundled_NetLab_knnfwd: PRESENT

Interpretation:
BioPatRec exposes a KNN option in OfflinePatRecTraining, but the referenced EvaluateKNN wrapper was not identified in the current checkout or inspected release tags. The generic bundled NetLab KNN implementation is present, but it is not sufficient evidence of the BioPatRec KNN training path.

Execution_attempted: NO
Failure_recorded: NO

## R09-A00 — Real-data preprocessing

Runtime: GNU Octave 8.4.0
Runtime_status: COMPATIBILITY_RUNTIME
Input: SigRecordings/SNR/test.mat
Repository_data: YES

Pipeline:
recSession -> RemoveTransient_cTp -> AddRestAsMovement -> GetData

Original_movements: 8
Movements_after_rest: 9
Window_samples: 400
Channels: 5

Training_windows_per_movement: 82
Validation_windows_per_movement: 41
Test_windows_per_movement: 83

trData_size: 400x5x9x82
vData_size: 400x5x9x41
tData_size: 400x5x9x83

Exit_Code: 0
Outcome: PASS

Source_Code_Changed: NO
Environment_Spec_Changed: NO
Data_Changed: NO
GUI_Bypassed: YES

Notes:
The repository-provided recording was successfully processed through the original BioPatRec preprocessing functions. GNU Octave is a compatibility runtime and is not documented by the artifact.

## R09-A01 — Real-data feature extraction

Input: SigRecordings/SNR/test.mat
Runtime: GNU Octave 8.4.0

Attempted_stage:
real preprocessing -> first training window -> GetSigFeatures

Outcome: FAIL
Exit_Code: 1

Failed_Layer: L4_EXPERIMENT_EXECUTION
Failure_Category: CODE
Failure_Subtype: INTERNAL_API_SIGNATURE_MISMATCH

Observed_Error:
'fFilter' undefined in GetSigFeatures at line 54.

Root_Cause:
GetSigFeatures currently requires the signature
GetSigFeatures(data, sF, fFilter, fID)
and uses fFilter unconditionally.

PatRec/UseDefaults.m retains legacy two-argument calls:
GetSigFeatures(data, sigTreated.sF)

Other current callers provide the third argument, including
GetAllSigFeatures.m and realtime feature-extraction paths.

Git history indicates fFilter was introduced in commit 1da2a228
while the UseDefaults caller remained inconsistent.

Source_Code_Changed: NO
Environment_Spec_Changed: NO
Data_Changed: NO

## R09-A02 — Feature extraction after minimal repair

Runtime: GNU Octave 8.4.0
Input: SigRecordings/SNR/test.mat

Intervention:
Supply fFilter='None' as the third argument to GetSigFeatures.

Reason:
This matches the repository's current GetSigFeatures API and the
fFilter='None' configuration established by UseDefaults.

Required_default_features:
tmabs: PRESENT
twl: PRESENT
tzc: PRESENT
tslpch2: PRESENT
tcard: PRESENT

Outcome: PASS
Exit_Code: 0

Source_Code_Changed: NO
Environment_Spec_Changed: NO
Data_Changed: NO
Command_Changed: YES

## R09-A03 — Full real-data feature matrices

Runtime: GNU Octave 8.4.0
Input: SigRecordings/SNR/test.mat

Features:
tmabs
twl
tzc
tslpch2
tcard

Channels: 5
Movements_including_rest: 9

Training_windows: 738
Validation_windows: 369
Test_windows: 747

trSet_size: 738x25
trOut_size: 738x9
vSet_size: 369x25
vOut_size: 369x9
tSet_size: 747x25
tOut_size: 747x9

Outcome: PASS
Exit_Code: 0

Source_Code_Changed: NO
Environment_Spec_Changed: NO
Data_Changed: NO
Command_Changed: YES

Notes:
Feature extraction uses the minimal fFilter='None' compatibility repair established in R09-A02.

## R09-A04 — NetLab MLP end-to-end attempt

Runtime: GNU Octave 8.4.0
Input: SigRecordings/SNR/test.mat
Algorithm: NetLab MLP
Output_Function: softmax
Topology: Single Classifier

Pre-classifier_pipeline:
preprocessing: PASS
feature_extraction: PASS
train_windows: 738
validation_windows: 369
test_windows: 747

Outcome: FAIL
Exit_Code: 1

Failed_Layer: L4_EXPERIMENT_EXECUTION
Failure_Category: DEPENDENCY
Failure_Subtype: INCOMPLETE_BUNDLED_NETLAB_DEPENDENCY

Observed_Error:
'foptions' undefined in NetLab_MLP_InitAndTrain.

Evidence:
foptions.m is absent from the current repository checkout.
foptions.m was not identified in inspected tags v1.0-v5.0.
Other bundled NetLab functions including mlp.m, netopt.m and scg.m are present and resolved successfully.
Independent NetLab distributions include foptions.m as part of the toolbox.

Root_Cause:
The NetLab dependency bundled with BioPatRec is incomplete for the MLP/GLM training path.

Source_Code_Changed: NO
Environment_Spec_Changed: NO
Data_Changed: NO

## External compatibility dependency — foptions

Purpose:
Restore the legacy MATLAB foptions API required by bundled NetLab 3.3.1.

Source_repository: https://github.com/bayesnet/bnt.git
Source_commit: bebba5f437b4e1e29169f0f3669df59fb5392e62

Local_path:
~/nckh_reproducibility/external/R09/compat/foptions.m

SHA256:
aa306a0a79ba4479987c6d78e872bcf4b5751024bac887812c267010343c9074

BioPatRec_source_modified: NO
Compatibility_dependency_external: YES

## R09-A05 — NetLab MLP after foptions compatibility repair

Intervention:
External foptions compatibility implementation.

foptions_repair: SUCCESS

Outcome: FAIL
Exit_Code: 1

Failed_Layer: L2_EXECUTION_ENVIRONMENT
Failure_Category: DEPENDENCY
Failure_Subtype: LEGACY_MATLAB_API_FCNCHK_MISSING_IN_OCTAVE

Observed_Error:
'fcnchk' undefined in NetLab scg.m.

Observed_semantics:
netopt invokes the optimizer using string function names:
'neterr' and 'netgrad'.
scg passes these through fcnchk and subsequently invokes them with feval.

Source_Code_Changed: NO
Data_Changed: NO

## R09-A06 — NetLab MLP after fcnchk compatibility repair

Runtime: GNU Octave 8.4.0
Input: SigRecordings/SNR/test.mat
Algorithm: NetLab MLP
Output_Function: softmax
Topology: Single Classifier
Seed: 2026

Compatibility_interventions:
1. External foptions implementation
2. Study-authored fcnchk pass-through shim

Outcome: PASS
Exit_Code: 0

Training_time_sec: 0.777161
Mean_test_time_sec: 0.000141623

Accuracy_percent_per_class:
class_1: 0
class_2: 0
class_3: 0
class_4: 0
class_5: 0
class_6: 0
class_7: 0
class_8: 0
class_9: 97.5904

Overall_accuracy_percent: 10.843373
Overall_F1: 0.195652174

Source_Code_Changed: NO
Data_Changed: NO
Environment_Spec_Changed: NO
Command_Changed: YES

Interpretation:
The real-data BioPatRec preprocessing, feature extraction, NetLab MLP
training, prediction, and evaluation pipeline executed successfully.

The observed accuracy is approximately chance level for a 9-class
problem and is strongly concentrated in class 9. Therefore successful
execution must not be interpreted as reproduction of reported scientific
performance.

## R09-A07 — Prediction-rule diagnostics

Purpose:
Diagnose the low scientific performance observed in R09-A06 without
changing the trained model or BioPatRec source code.

Outcome: PASS
Exit_Code: 0

Test_samples: 747

BioPatRec_threshold_rule:
NetLab_MLPTest uses find(round(outVector)).

No_prediction_count: 666
Multi_prediction_count: 0

Threshold_prediction_counts:
Open_Hand: 0
Close_Hand: 0
Flex_Hand: 0
Extend_Hand: 0
Pronation: 0
Supination: 0
Flex_Elbow: 0
Extend_Elbow: 0
Rest: 81

A06_reported_accuracy_percent: 10.843373494
Manual_threshold_accuracy_percent: 10.843373494
Threshold_accuracy_delta: 0

Argmax_diagnostic_accuracy_percent: 52.610441767

Mean_max_softmax: 0.290181802
Min_max_softmax: 0.161106496
Max_max_softmax: 0.794074403

Interpretation:
The NetLab MLP did not simply collapse to the Rest class.
The low BioPatRec-reported accuracy is primarily associated with the
decision rule requiring an output to round to one, which causes most
9-class softmax predictions to become no-prediction.

Argmax is diagnostic only and is not part of the reproduced BioPatRec
decision rule. Therefore the 52.61% argmax result must not be reported
as reproduced BioPatRec performance.

Source_Code_Changed: NO
Data_Changed: NO
Scientific_Model_Changed: NO

## NetLab MLP decision-rule history

Current_rule:
NetLab_MLPTest computes softmax outputs using mlpfwd and accepts
movements using find(round(outVector)), described in source as
accepting predictions over 50 percent.

Rule_origin_commit: 1da2a228
Rule_present_v4.0: YES
Rule_present_v5.0: YES
Rule_present_HEAD: YES

Decision_rule_regression: NO_EVIDENCE

Softmax_behavior:
mlpfwd normalizes exp(a) by the row-wise sum, producing standard
softmax outputs.

Relation_to_R09_A07:
666 of 747 test samples produced no accepted movement under the
preserved threshold rule.

The diagnostic argmax accuracy of 52.610441767 percent is not part
of BioPatRec's reproduced decision rule and must not be reported as
reproduced BioPatRec performance.

## Reported-result comparison

Repository_test_data:
SigRecordings/SNR/test.mat

Test_data_SHA256:
4166c0130ade641c943652f820f099acb46ac4f840cd4352e6d2084bd816cfe8

Test_data_history:
Present at BioPatRec v5.0 release commit 16bd233.

Repository_reference_to_test_mat: NOT_IDENTIFIED
Expected_accuracy_for_exact_configuration: NOT_AVAILABLE
Reported_result_comparison: NOT_AVAILABLE

Interpretation:
The inspected artifact does not provide a documented expected numerical
result for the exact repository data and NetLab MLP configuration used
in the compatibility execution.

Therefore the observed 10.843373 percent BioPatRec accuracy must not be
described as either reproduction or failure-to-reproduce of a published
numerical result.

The 52.610442 percent argmax value from R09-A07 is diagnostic only and
is not part of the preserved BioPatRec decision rule.

## L5 — Preservation and Verification

Release_tags: PRESENT
Release_tags_identified: v1.0,v2.0,v3.0,v4.0,v5.0

CI_configuration: ABSENT
Automated_test_suite: NOT_IDENTIFIED

Test_named_scripts_and_functions: PRESENT

Interpretation:
The repository contains numerous files named Test or related to
evaluation, but no automated CI or repository-level automated test
harness was identified.

README_reproduction_instructions: ABSENT
README_environment_version_pin: ABSENT
Persistent_identifier: NOT_IDENTIFIED
DOI_or_Zenodo_identifier: NOT_IDENTIFIED

L5_result: PARTIAL

# Execution Attempt Summary

## R09-A00
Purpose: Real-data preprocessing
Pipeline:
test.mat -> RemoveTransient_cTp -> AddRestAsMovement -> GetData

Outcome: PASS
Exit_Code: 0

Observed:
nM_original: 8
nM_after_rest: 9
nW: 206
trSets: 82
vSets: 41
tSets: 83

trData_size: 400x5x9x82
vData_size: 400x5x9x41
tData_size: 400x5x9x83

Source_Code_Changed: NO
Data_Changed: NO

## R09-A01
Purpose: First real-data feature extraction

Outcome: FAIL
Exit_Code: 1

Failed_Layer: L4_EXPERIMENT_EXECUTION
Failure_Category: CODE
Failure_Subtype: INTERNAL_API_SIGNATURE_MISMATCH

Observed_Error:
GetSigFeatures references fFilter although the legacy UseDefaults call
supplies only two arguments.

Source_Code_Changed: NO
Data_Changed: NO

## R09-A02
Purpose: Feature extraction after minimal call-level repair

Intervention:
Supply fFilter='None', consistent with the configuration already selected
by UseDefaults.

Outcome: PASS
Exit_Code: 0

Source_Code_Changed: NO
Environment_Spec_Changed: NO
Data_Changed: NO
Command_Changed: YES

## R09-A03
Purpose: Full real-data feature extraction and set construction

Outcome: PASS
Exit_Code: 0

Selected_features:
tmabs
twl
tzc
tslpch2
tcard

Training_windows: 738
Validation_windows: 369
Test_windows: 747

trSet_size: 738x25
vSet_size: 369x25
tSet_size: 747x25

Source_Code_Changed: NO
Data_Changed: NO

## R09-A04
Purpose: End-to-end NetLab MLP execution

Outcome: FAIL
Exit_Code: 1

Failed_Layer: L4_EXPERIMENT_EXECUTION
Failure_Category: DEPENDENCY
Failure_Subtype: MISSING_LEGACY_MATLAB_OPTIMIZATION_API

Observed_Error:
foptions undefined.

Interpretation:
Bundled NetLab 3.3.1 requires the legacy MATLAB foptions API.
The GNU Octave compatibility runtime does not provide it.

Source_Code_Changed: NO
Data_Changed: NO

## R09-A05
Purpose: Retry after external foptions compatibility repair

foptions_repair: SUCCESS

Outcome: FAIL
Exit_Code: 1

Failed_Layer: L2_EXECUTION_ENVIRONMENT
Failure_Category: DEPENDENCY
Failure_Subtype: LEGACY_MATLAB_API_FCNCHK_MISSING_IN_OCTAVE

Observed_Error:
fcnchk undefined in NetLab scg.m.

Source_Code_Changed: NO
Data_Changed: NO

## R09-A06
Purpose: End-to-end execution after compatibility repairs

Runtime: GNU Octave 8.4.0
Algorithm: NetLab MLP
Output_Function: softmax
Topology: Single Classifier
Seed: 2026

Compatibility_interventions:
1. External foptions implementation
2. Study-authored fcnchk pass-through shim

Outcome: PASS
Exit_Code: 0

Training_time_sec: 0.777161
Mean_test_time_sec: 0.000141623

Overall_accuracy_percent: 10.843373
Overall_F1: 0.195652174

Class_1_accuracy_percent: 0
Class_2_accuracy_percent: 0
Class_3_accuracy_percent: 0
Class_4_accuracy_percent: 0
Class_5_accuracy_percent: 0
Class_6_accuracy_percent: 0
Class_7_accuracy_percent: 0
Class_8_accuracy_percent: 0
Class_9_Rest_accuracy_percent: 97.5904

Source_Code_Changed: NO
Data_Changed: NO

## R09-A07
Purpose: Diagnose A06 low classifier performance

Outcome: PASS
Exit_Code: 0

Test_samples: 747
No_prediction_count: 666
Multi_prediction_count: 0

Threshold_Rest_predictions: 81

BioPatRec_accuracy_percent: 10.843373494
Manual_threshold_accuracy_percent: 10.843373494
Threshold_accuracy_delta: 0

Argmax_diagnostic_accuracy_percent: 52.610441767

Mean_max_softmax: 0.290181802
Min_max_softmax: 0.161106496
Max_max_softmax: 0.794074403

Interpretation:
The trained model did not simply collapse to Rest.
The preserved BioPatRec >50-percent acceptance rule caused 666 of 747
test samples to produce no accepted prediction.

The argmax result is diagnostic only and is not a reproduced BioPatRec
scientific result.

Source_Code_Changed: NO
Scientific_Model_Changed: NO
Data_Changed: NO

# Final Five-Layer Assessment

## L1 — Code Identity

Repository: PRESENT
Exact_commit: PRESENT
Commit: 0eb224645e5815033d983988b1dca156d0c42e8f
Working_tree_clean: PRESENT
License: PRESENT
Release_tags: PRESENT
Persistent_identifier: NOT_IDENTIFIED

L1_result: PRESENT

## L2 — Execution Environment

Documented_runtime: MATLAB
Exact_MATLAB_version_pin: ABSENT
GNU_Octave_support_documented: ABSENT

Compatibility_runtime:
GNU Octave 8.4.0

Octave_signal: 1.4.5
Octave_statistics: 1.6.3

Compatibility_repairs_required:
- legacy foptions compatibility implementation
- study-authored fcnchk compatibility shim

Original_artifact_environment_exactly_reconstructed: NO
BioPatRec_source_modified: NO

L2_result: PARTIAL
Execution_environment_status: PASS_AFTER_COMPATIBILITY_REPAIR

## L3 — Data and Model Provenance

Repository_real_recording: PRESENT
Dataset:
SigRecordings/SNR/test.mat

Dataset_SHA256:
4166c0130ade641c943652f820f099acb46ac4f840cd4352e6d2084bd816cfe8

Dataset_present_in_release_history: PRESENT
Exact_benchmark_role_documented: NOT_IDENTIFIED

External_pretrained_model_required: NO

Bundled_NetLab_version: 3.3.1
Bundled_NetLab_date: 18-Jun-2004

Expected_numerical_result_for_exact_configuration: NOT_AVAILABLE

L3_result: PARTIAL

## L4 — Experiment Execution

Real_data_preprocessing: PASS
Real_data_feature_extraction: PASS_AFTER_MINIMAL_REPAIR
Full_feature_matrix_construction: PASS
NetLab_MLP_training: PASS_AFTER_COMPATIBILITY_REPAIR
Test_evaluation: PASS

End_to_end_real_data_execution: PRESENT

Scientific_source_code_changed: NO
Scientific_data_changed: NO

Observed_BioPatRec_accuracy_percent: 10.843373494

Diagnostic_argmax_accuracy_percent: 52.610441767
Diagnostic_argmax_is_artifact_result: NO

Published_result_comparison: NOT_AVAILABLE

Interpretation:
The artifact's real-data preprocessing, feature extraction, NetLab MLP
training, prediction, and evaluation pipeline was executed successfully.

Successful execution required compatibility interventions because the
available modern GNU Octave runtime does not implement legacy MATLAB
APIs assumed by the bundled NetLab code.

No documented numerical reference for the exact tested configuration was
identified. Therefore this study does not claim reproduction or
failure-to-reproduce of a published numerical accuracy.

L4_result: PRESENT_AFTER_COMPATIBILITY_REPAIR

## L5 — Preservation and Verification

Release_tags: PRESENT
CI_configuration: ABSENT
Automated_test_suite: NOT_IDENTIFIED
Test_named_functions: PRESENT
Reproduction_instructions: ABSENT
Environment_version_pin: ABSENT
DOI_or_Zenodo_identifier: NOT_IDENTIFIED

Environment_snapshot: PRESENT
Compatibility_file_checksums: PRESENT
Attempt_logs: PRESENT

L5_result: PARTIAL

# Final Reproducibility Classification

Artifact_ID: R09
Artifact: BioPatRec

Final_Class: B

Classification_basis:
The artifact could be executed end-to-end on real repository data after
minimal compatibility interventions, without modifying BioPatRec's
scientific source code or data.

The execution is not an exact reconstruction of the original MATLAB
environment. Legacy MATLAB APIs required compatibility replacements,
documentation of the execution environment is incomplete, automated CI
and repository-level reproduction tests were not identified, and no
documented numerical reference result for the exact configuration was
available.

Therefore R09 is classified as Class B rather than an exact,
out-of-the-box reproduction.

Source_Code_Changed: NO
Data_Changed: NO
Compatibility_Repair_Required: YES
End_to_end_execution: YES
Published_numerical_result_reproduced: NOT_CLAIMED
