# R08 Reproducibility Record

## Artifact
Artifact_ID: R08
Name: generic-neuromotor-interface
Repository: https://github.com/facebookresearch/generic-neuromotor-interface
Commit: b6bf250e2be5a67b23488104335373cdb87a15c9

## L1 — Code Identity
Repository_available: PRESENT
Exact_commit_identified: PRESENT
Working_tree_clean: PRESENT
License_available: PRESENT
Release_or_tag: ABSENT
Persistent_identifier: UNKNOWN

L1_result: PRESENT

## R08-A01

Type: ENVIRONMENT_RECONSTRUCTION_RETRY
Command: conda env create -f environment.yml
Outcome: FAILURE
Exit_code: 1

Failed_Layer: L2_EXECUTION_ENVIRONMENT
Failure_Category: HARDWARE
Failure_Subtype: DISK_SPACE_EXHAUSTED

Observed_error: "[Errno 28] No space left on device"
Affected_packages: pytorch-2.4.1, libcublas-12.4.5.8, mkl-2023.1.0

Source_Code_Changed: NO
Environment_Spec_Changed: NO
Data_Changed: NO
Command_Changed: NO

Interpretation:
Environment reconstruction failed during package extraction because the reproduction host exhausted disk capacity.

## R08 L2 Runtime Verification

Environment_reconstruction_attempt_R08_A02: SUCCESS
Python: 3.12.7
PyTorch: 2.4.1
Torch_CUDA_build: 12.4
CUDA_available: False
pip_check: PASS

Local_package_install: SUCCESS
generic_neuromotor_interface_import: SUCCESS

pytorch_lightning_version: 1.8.6
pytorch_lightning_import: FAILURE

Observed_setuptools: 84.0.0
pkg_resources_import: FAILURE

Failed_Layer: L2_EXECUTION_ENVIRONMENT
Failure_Category: DEPENDENCY
Failure_Subtype: SETUPTOOLS_PKG_RESOURCES_REMOVAL

Root_cause:
environment.yml pins pytorch-lightning==1.8.6 but does not pin setuptools. The reconstructed 2026 environment resolved setuptools 84.0.0, which no longer provides pkg_resources required by this Lightning version.

Source_Code_Changed: NO
Environment_Spec_Changed: NO
Scientific_Command_Changed: NO

## R08 L2 Compatibility Repair

Observed_setuptools: 84.0.0
Observed_failure: ModuleNotFoundError: No module named 'pkg_resources'

Intervention:
Runtime setuptools downgraded from 84.0.0 to 81.0.0.

setuptools_after: 81.0.0
pkg_resources_import: SUCCESS
pytorch_lightning_import: SUCCESS
pytorch_lightning_version: 1.8.6

Source_Code_Changed: NO
Environment_Spec_Changed: NO
Runtime_Dependency_Changed: YES

L2_result: PASS_AFTER_COMPATIBILITY_REPAIR

## L3 Discrete Gestures Mini Data

Task: discrete_gestures
Small_subset_download: SUCCESS
Extracted_size: 1.1G

HDF5_count: 3
HDF5_loadable: PRESENT
HDF5_keys: data,prompts,stages

Corpus_csv: PRESENT
Corpus_rows: 1192

Mini_train_file: PRESENT
Mini_val_file: PRESENT
Mini_test_file: PRESENT

Dataset_accessible: PRESENT
Mini_dataset_locally_available: PRESENT

## R08-A03

Type: DOCUMENTED_MINI_SANITY_TRAIN_EVAL
Task: discrete_gestures

Command:
python -m generic_neuromotor_interface.train --config-name=discrete_gestures trainer.max_epochs=1 trainer.accelerator=cpu data_module/data_split=discrete_gestures_mini_split

Seed: 0
Epochs: 1
Accelerator: CPU
Data_split: discrete_gestures_mini_split

Outcome: SUCCESS
Exit_code: 0

Training_completed: YES
Validation_completed: YES
Testing_completed: YES
Checkpoint_created: YES

Best_val_accuracy: 1.0
val_accuracy: 1.0
val_loss: 0.7166435718536377
test_loss: 0.7142913937568665
test_cler: 0.8031250238418579

Source_Code_Changed: NO
Scientific_Command_Changed: NO
Data_Changed: NO

Runtime_Compatibility_Repair:
setuptools 84.0.0 -> 81.0.0

Experiment_executes: PRESENT
Reported_result_reproduced: UNKNOWN

Note:
The documented 1-epoch CPU mini-subset sanity workflow completed successfully. The original terminal output was not tee-captured into attempt_03.log; generated Hydra run artifacts are preserved separately.

## R08-A03

Type: DOCUMENTED_MINI_SANITY_TRAIN_EVAL
Task: discrete_gestures

Command:
python -m generic_neuromotor_interface.train --config-name=discrete_gestures trainer.max_epochs=1 trainer.accelerator=cpu data_module/data_split=discrete_gestures_mini_split

Seed: 0
Epochs: 1
Accelerator: CPU
Data_split: discrete_gestures_mini_split

Outcome: SUCCESS
Exit_code: 0

Training_completed: YES
Validation_completed: YES
Testing_completed: YES
Checkpoint_created: YES

Best_val_accuracy: 1.0
val_accuracy: 1.0
val_loss: 0.7166435718536377
test_loss: 0.7142913937568665
test_cler: 0.8031250238418579

Source_Code_Changed: NO
Scientific_Command_Changed: NO
Data_Changed: NO

Runtime_Compatibility_Repair:
setuptools 84.0.0 -> 81.0.0

Experiment_executes: PRESENT
Reported_result_reproduced: UNKNOWN

Evidence:
Hydra run directory: logs/2026-08-23/00-25-12
Best checkpoint: logs/2026-08-23/00-25-12/lightning_logs/version_0/checkpoints/epoch=0-step=1.ckpt

Note:
The original A03 terminal stdout was not tee-captured into attempt_03.log. Exit status was subsequently confirmed as 0 and generated Hydra/Lightning artifacts are preserved.

## L4 Reported-Result Reproduction Assessment

Official_checkpoint_accessible: PRESENT
Official_checkpoint_loadable: PRESENT

Official_test_only_evaluation_supported_by_code: YES

Full_discrete_gestures_archive_bytes: 33361018880
Full_test_dataset_files: 10

Full_dataset_locally_available: NO
Host_free_disk_at_assessment: 2.5G

Observation:
WindowedEmgDataModule is stage-aware and can construct only the test dataset when Lightning invokes setup(stage="test").

Data_distribution_limitation:
The documented downloader distributes the full discrete-gestures data through a single full_data.tar archive. No documented test-only dataset download mechanism was identified.

Reported_result_reproduced: NO
Reported_result_status: NOT_ATTEMPTED_RESOURCE_REQUIREMENT

Reason:
The official full-data archive exceeds available storage on the reproduction host.

Interpretation:
The limitation is a host-storage/data-packaging constraint, not an execution failure of the scientific code.

Source_Code_Changed: NO
Scientific_Command_Changed: NO

## L5 Preservation / Automated Verification

Repository_still_available: PRESENT
Continuous_integration: PRESENT

CI_main: PRESENT
CI_cpu_real_data: PRESENT
CI_gpu_real_data: PRESENT

Unit_tests: PRESENT
Integration_tests: PRESENT
Real_data_integration_tests: PRESENT
Real_checkpoint_integration_tests: PRESENT

Automated_reproduction_test: PARTIAL

Reason:
The repository includes automated CPU and GPU integration workflows using real small-subset data and real checkpoints, but these workflows explicitly exclude full_data and therefore do not reproduce the complete published benchmark.

Formal_release: ABSENT
Git_tag: ABSENT
Persistent_identifier: ABSENT

L5_result: PARTIAL

## Official Small-Subset Numerical Reference Verification

Task: discrete_gestures
Data: REAL_SMALL_SUBSET
Checkpoint: OFFICIAL_PRETRAINED
Accelerator: CPU
Seed: 0

Expected_metric: test_cler
Expected_value: 0.0131
Artifact_tolerance_atol: 0.001

Observed_test_cler: 0.01310534868389368
Observed_test_loss: 0.019127728417515755
Absolute_difference: 0.00000534868389368

Within_artifact_tolerance: YES
Reference_check: PASS
Exit_code: 0

Official_small_subset_reference_reproduced: PRESENT

Interpretation:
The artifact-provided numerical reference for discrete_gestures using real small-subset data and the official pretrained checkpoint was reproduced within the tolerance encoded by the repository's integration tests.

Published_full_data_result_reproduced: NO
Published_full_data_status: NOT_ATTEMPTED_RESOURCE_REQUIREMENT

Reason:
The full discrete_gestures archive is approximately 33.36 GB and exceeded available storage on the reproduction host.

Source_Code_Changed: NO
Scientific_Command_Changed: NO
Data_Changed: NO

Evidence:
logs/R08/l5_real_small_reference_check.log

## L5 Local Verification

Default_pytest: PASS
Tests_collected: 82
Tests_selected: 10
Tests_passed: 10
Tests_failed: 0
Tests_deselected: 72
Warnings: 24
Exit_code: 0

Unit_test_verification: PRESENT

Evidence:
logs/R08/l5_unit_tests.log

## Final R08 Assessment

L1_CODE_IDENTITY: PRESENT

L2_EXECUTION_ENVIRONMENT: PASS_AFTER_COMPATIBILITY_REPAIR
Environment_reconstructed: YES
Runtime_dependency_repair: setuptools 84.0.0 -> 81.0.0
Scientific_source_changed: NO
Environment_spec_changed: NO

L3_DATA_MODEL_PROVENANCE: PRESENT
Mini_dataset_available: YES
Official_checkpoint_available: YES
Official_checkpoint_loadable: YES

L4_EXPERIMENT_EXECUTION: PRESENT
Documented_CPU_mini_workflow: SUCCESS
Official_small_subset_reference: REPRODUCED_WITHIN_ARTIFACT_TOLERANCE

Small_subset_expected_test_cler: 0.0131
Small_subset_observed_test_cler: 0.01310534868389368
Small_subset_atol: 0.001

Full_data_reported_result: NOT_ATTEMPTED_RESOURCE_REQUIREMENT
Full_archive_bytes: 33361018880

L5_PRESERVATION_VERIFICATION: PARTIAL
CI_available: YES
Unit_tests_available: YES
CPU_real_data_integration: YES
GPU_real_data_integration: YES
Local_unit_tests_passed: YES
Automated_full_benchmark_reproduction: NO
Formal_release_or_tag: ABSENT
Persistent_identifier: ABSENT

Scientific_source_changes: 0
Scientific_command_changes: 0

Final_executability_class: B
