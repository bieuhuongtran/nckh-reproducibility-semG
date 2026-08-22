# R07 Reproducibility Record

## 1. Artifact
Artifact_ID: R07
Name: emg2pose
Repository: https://github.com/facebookresearch/emg2pose
Commit: 5f6f62b1a0a08426adffe55900842e75a8adb38c
Auditor: TODO
Date: 2026-08-22

## 2. L1 — Code Identity
Repository_available: PRESENT
Exact_commit: PRESENT
License: PRESENT
Release_or_tag: TODO
Persistent_identifier: TODO
L1_note: TODO

## 3. L2 — Execution Environment
Environment_file: environment.yml
Python: 3.10.13
PyTorch: 2.3.1
CUDA_build: 12.1
CUDA_available: False
pip_check: PASS

### R07-A00
Command: conda env create -f environment.yml
Exit_code: 1
Outcome: FAILURE
Failed_Layer: L2_EXECUTION_ENVIRONMENT
Failure_Category: OTHER
Failure_Subtype: CONDA_CHANNEL_TOS_POLICY_CHANGE
Intervention: Accept Conda ToS

### R07-A01
Command: conda env create -f environment.yml
Exit_code: 0
Outcome: SUCCESS

Source_Code_Changed: NO
Environment_Spec_Changed: NO
Data_Changed: NO
Command_Changed: NO

emg2pose_import: SUCCESS
UmeTrack_install: SUCCESS
kinematics_import: SUCCESS
visualization_import: SUCCESS
generic_hand_model: PRESENT

L2_result: PASS_AFTER_ONE_POLICY_INTERVENTION
L2_note: TODO

## 4. L3 — Data / Model Provenance
Dataset_name: TODO
Dataset_source: TODO
Dataset_version: TODO
Dataset_size: TODO
Dataset_accessible: UNKNOWN
Data_split_documented: TODO

Checkpoint_name: TODO
Checkpoint_source: TODO
Checkpoint_accessible: UNKNOWN

L3_result: TODO
L3_note: TODO

## 5. L4 — Experiment Execution
Training_command: TODO
Evaluation_command: TODO
Config: TODO
Seed: TODO
Hyperparameters: TODO

Experiment_attempt: TODO
Experiment_command: TODO
Exit_code: TODO
Experiment_executes: UNKNOWN

Reported_metric: TODO
Reported_value: TODO
Reproduced_value: TODO
Difference: TODO
Within_tolerance: TODO

Reported_result_reproduced: UNKNOWN
L4_result: TODO
L4_note: TODO

## 6. L5 — Preservation / Verification
Repository_still_available: PRESENT
Continuous_integration: PRESENT
Formal_release: TODO
Persistent_identifier: TODO
Automated_tests: TODO
Automated_reproduction_test: UNKNOWN
Maintenance_status: TODO

L5_result: TODO
L5_note: TODO

## 7. Repair Summary
Failed_attempts: 1
Interventions: 1
Source_code_changes: 0
Environment_spec_changes: 0
Data_changes: 0
Command_changes: 0

Additional_repairs: TODO

## 8. Final Result
L1_final: TODO
L2_final: TODO
L3_final: TODO
L4_final: TODO
L5_final: TODO

Main_bottleneck: TODO
Final_class: TODO
Final_conclusion: TODO

## 9. Evidence
attempt_00: logs/R07/attempt_00.log
attempt_01: logs/R07/attempt_01.log
environment: logs/R07/environment_verification.log
imports: logs/R07/import_verification.log
umetrack: logs/R07/umetrack_installation.log
post_umetrack: logs/R07/post_umetrack_import_verification.log

## L3 Accessibility Verification

Metadata_accessible: PRESENT
Mini_dataset_accessible: PRESENT
Full_dataset_accessible: PRESENT
Checkpoint_archive_accessible: PRESENT

Metadata_HTTP: 206
Mini_dataset_HTTP: 206
Full_dataset_HTTP: 206
Checkpoint_archive_HTTP: 206

Dataset_name: emg2pose dataset
Dataset_source: Meta hosted S3 artifact
Dataset_version: UNKNOWN
Dataset_size: Full 431 GiB; Mini approximately 600 MiB
Data_split_documented: PRESENT

Checkpoint_source: Meta hosted S3 checkpoint archive
Checkpoint_accessible: PRESENT

L3_accessibility_result: PASS

## L3 Mini Dataset Verification

Mini_dataset_download: SUCCESS
Mini_dataset_archive_size: ~617 MiB
Mini_dataset_extracted_size: 618 MiB
Mini_dataset_location: /home/bieuhuong/emg2pose_dataset_mini
Metadata_csv: PRESENT
HDF5_recordings: PRESENT

Dataset_accessible: PRESENT
Mini_dataset_accessible: PRESENT
Data_download_changed: NO
Data_preprocessing_changed: NO

L3_current_result: MINI_DATASET_AVAILABLE_AND_EXTRACTED

## R07-I02

Reason: R07-A02 failed before scientific execution because lightning_fabric imports pkg_resources.

Observed_setuptools: 84.0.0
pkg_resources: MISSING

Root_cause: pkg_resources was removed from setuptools starting at v82.0.0.

Intervention: Downgrade setuptools to the last pre-removal major version.
Target: setuptools==81.0.0

Intervention_Type: DEPENDENCY_REPAIR
Source_Code_Changed: NO
Environment_Spec_Changed: NO
Runtime_Dependency_Changed: YES
Data_Changed: NO
Scientific_Command_Changed: NO

## R07-A03

Type: DOCUMENTED_SANITY_TRAIN_EVAL_RETRY

Previous_failure:
R07-A02 — SETUPTOOLS_PKG_RESOURCES_REMOVAL

Intervention:
setuptools 84.0.0 -> 81.0.0

Scientific_command_changed: NO
Source_code_changed: NO
Environment_spec_changed: NO
Runtime_dependency_changed: YES
Data_changed: NO

Outcome: SUCCESS
Exit_code: 0

Training_completed: YES
Epochs_completed: 5
Validation_completed: YES
Testing_completed: YES
Checkpoint_created: YES

val_loss: 0.9870060682296753
val_mae: 0.4349382519721985

test_loss: 0.5881644487380981
test_mae: 0.23831716179847717
test_fingertip_distance: 34.9847297668457
test_landmark_distance: 21.361804962158203

Experiment_executes: PRESENT
GPU_required_for_sanity_workflow: NO

Reported_result_reproduced: UNKNOWN

Interpretation:
The documented mini-dataset sanity training and evaluation workflow completed successfully after one dependency repair restoring pkg_resources compatibility.

Raw_log:
logs/R07/attempt_03.log

## R07-A03

Type: DOCUMENTED_SANITY_TRAIN_EVAL_RETRY

Previous_failure:
R07-A02 — SETUPTOOLS_PKG_RESOURCES_REMOVAL

Intervention:
setuptools 84.0.0 -> 81.0.0

Scientific_command_changed: NO
Source_code_changed: NO
Environment_spec_changed: NO
Runtime_dependency_changed: YES
Data_changed: NO

Outcome: SUCCESS
Exit_code: 0

Training_completed: YES
Epochs_completed: 5
Validation_completed: YES
Testing_completed: YES
Checkpoint_created: YES

val_loss: 0.9870060682296753
val_mae: 0.4349382519721985

test_loss: 0.5881644487380981
test_mae: 0.23831716179847717
test_fingertip_distance: 34.9847297668457
test_landmark_distance: 21.361804962158203

Experiment_executes: PRESENT
GPU_required_for_sanity_workflow: NO

Reported_result_reproduced: UNKNOWN

Interpretation:
The documented mini-dataset sanity training and evaluation workflow completed successfully after one dependency repair restoring pkg_resources compatibility.

Raw_log:
logs/R07/attempt_03.log

## L3 Official Checkpoint Verification

Checkpoint_download: SUCCESS
Checkpoint_extract: SUCCESS
Checkpoint_archive_size: 278M
Official_checkpoint_count: 5
Checkpoint_loadable: PRESENT
Checkpoint_hyperparameters: PRESENT
Checkpoint_SHA256_recorded: PRESENT

tracking_vemg2pose_sha256: 629783b2b1e8bc1316190fc2a57ba95396dd0d6b59cfbb38543fc6ad8bd61ae5

Model_checkpoint_identified: PRESENT
Model_checkpoint_accessible: PRESENT

L3_result: PASS_FOR_AVAILABLE_MINI_DATA_AND_OFFICIAL_CHECKPOINTS

## L4 Full Evaluation Requirement

Full_split_rows: 25253
Train_files: 17136
Validation_files: 1950
Test_files: 6167

Generalization_none: 17136
Generalization_user: 3790
Generalization_stage: 3539
Generalization_user_stage: 788

Datamodule_setup_stage_aware: NO

Observation:
WindowedEmgDataModule.setup() ignores the Lightning stage argument and always constructs train, validation, and test datasets.

Consequence:
The documented evaluation-only workflow still requires the complete full dataset because all train/val/test HDF5 paths are instantiated during setup.

Full_dataset_size: 431 GiB
Full_dataset_downloaded: NO

Sanity_workflow_reproduced: PRESENT
Official_checkpoint_accessible: PRESENT
Official_checkpoint_loadable: PRESENT

Reported_result_reproduced: UNKNOWN
Reported_result_reproduction_status: NOT_ATTEMPTED_FULL_DATASET_RESOURCE_REQUIREMENT

Source_code_changed: NO

## L5 Final Verification

Repository_still_available: PRESENT
Continuous_integration: PRESENT
Automated_unit_tests: PRESENT
CI_test_command: pytest emg2pose --ignore=emg2pose/fb

Local_CI_test_result: PASS
Tests_passed: 3
Tests_failed: 0
Warnings: 17
Exit_code: 0

Formal_release: ABSENT
Git_tag: ABSENT
Persistent_identifier: ABSENT
Automated_reproduction_test: ABSENT

L5_result: PARTIAL

Interpretation:
The repository includes continuous integration and automated unit tests, and the documented CI test suite passes in the reconstructed environment. However, no formal release/tag or persistent archive identifier was identified, and CI does not reproduce the scientific training/evaluation benchmark.

## Final R07 Assessment

L1_final: PRESENT
L2_final: PASS_AFTER_COMPATIBILITY_REPAIRS
L3_final: PRESENT
L4_executability_final: PRESENT
L4_reported_result_final: NOT_ATTEMPTED_RESOURCE_REQUIREMENT
L5_final: PARTIAL

Execution_attempts:
R07-A00 = FAILURE
R07-A01 = SUCCESS
R07-A02 = FAILURE
R07-A03 = SUCCESS

Compatibility_interventions: 2
Scientific_source_code_changes: 0
Scientific_command_changes: 0
Data_modifications: 0

Main_observed_bottleneck:
Execution-environment drift.

Observed_failures:
1. Conda channel Terms-of-Service policy change.
2. setuptools 84.0.0 removal of pkg_resources required by the artifact's Lightning dependency.

Successful_execution:
The README-documented 5-epoch mini-dataset sanity train/eval workflow completed successfully with validation, testing, and checkpoint generation.

Reported_result_reproduced: NO
Reported_result_status: NOT_ATTEMPTED
Reason:
The documented full checkpoint evaluation requires construction of train, validation, and test datasets from the complete 431 GiB dataset. The full benchmark was therefore not executed in this audit.

Final_executability_class: B

Final_conclusion:
R07 remains executable after minimal environment-level compatibility interventions. No scientific source-code or scientific-command modification was required. The artifact's sanity workflow and automated tests execute successfully. Full numerical reproduction of the paper's reported benchmark was not attempted because it requires the complete 431 GiB dataset.
