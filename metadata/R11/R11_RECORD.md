# R11 Reproducibility Record

Artifact_ID: R11

Artifact: adamyo

Paper:
Surface EMG-Based Inter-Session Gesture Recognition Enhanced by Deep Domain Adaptation

Publication_Year: 2017

Repository:
https://github.com/Answeror/adamyo

## L1 — Code Identity

Repository_available: PRESENT

Exact_commit:
91508bc5230eb382f43848cc802219f1e9c764c2

Branch:
master

Working_tree_clean: PRESENT

Release_tags: ABSENT

License: PRESENT
License_file: LICENSE

L1_result: PRESENT

## L2 — Execution Environment

Documented_OS:
Ubuntu 14.04 / Linux capable of running Docker

Documented_container_runtime:
Docker + NVIDIA Docker

Documented_execution_image:
answeror/sigr:2016-09-21

Base_CUDA_image:
nvidia/cuda:7.5-cudnn5-devel

CUDA_version:
7.5

cuDNN_version:
5

MXNet_base_commit:
f2684a6

MXNet_scientific_build_commit:
7a485bb

MXNet_additional_source_commit:
887491d

BLAS:
OpenBLAS

Environment_preservation_notes:
Dockerfiles are present and several core components are commit/version
pinned. However, package versions are not fully pinned and the build
contains mutable operations including git checkout master and git pull.

Host_Docker:
PRESENT
Host_Docker_version:
29.7.2

Host_legacy_nvidia_docker_command:
ABSENT

Host_NVIDIA_GPU_runtime:
ABSENT

Host_nvidia_smi:
ABSENT

Local_documented_image:
ABSENT

Original_documented_execution_path_currently_available_on_host:
NO

Scientific_execution_attempted:
NO

Failure_recorded:
NO

L2_result:
PARTIAL

### Documented Container Image Availability Check

Image_reference:
answeror/sigr:2016-09-21

Registry_reference_resolved:
YES

Image_download_started:
YES

Image_pull_completed:
NO

Observed_error:
Docker failed while unpacking a downloaded image layer into the local
overlayfs/content store because a referenced content digest was not
found.

Docker_pull_exit_code:
1

Scientific_execution_reached:
NO

Artifact_failure_recorded:
NO

Interpretation:
The documented image tag remains resolvable from the registry.
This attempt does not establish that the historical image is unavailable.
The observed failure occurred during local Docker image unpack/content
storage and is therefore treated as a host/container-runtime issue
pending further inspection.

### Container Image State After Pull Attempt

Historical_image_manifest:
PRESENT

Historical_image_digest:
sha256:ce9950cf24e48536d1d5e45544f22b4bb935692df51f1b9bd7bc7d76aa7bd769

Historical_image_created:
2016-09-21T11:59:21Z

Image_architecture:
amd64

Image_config_CUDA:
7.5

Image_config_cuDNN:
5

Image_config_PYTHONPATH:
/mxnet/python

Local_image_metadata:
PRESENT

Local_image_filesystem_materialization:
INCOMPLETE

Docker_image_list_reported_size:
23.7kB

Image_config_expected_size_bytes:
1260258414

Available_host_disk_space_during_pull:
13G

Disk_space_exhaustion_observed:
NO

Current_interpretation:
The historical Docker image remains resolvable and its manifest/config
metadata are available. However, the image filesystem layers were not
successfully materialized by the current Docker/containerd snapshotter.
The previous pull failure must therefore not be interpreted as evidence
that the registry tag itself has disappeared.

Scientific_execution_attempted:
NO

Artifact_failure_recorded:
NO

### Historical Image Materialization Probe

Docker_image_history_readable:
YES

Historical_build_history_preserved:
YES

Container_create_probe:
FAIL

Container_create_exit_code:
1

Observed_failure:
The current Docker/containerd runtime could read the historical image
manifest, configuration, and build history, but failed when attempting
to materialize the image root filesystem.

Failure_stage:
L2_EXECUTION_ENVIRONMENT

Failure_category:
DEPENDENCY

Failure_subtype:
LEGACY_CONTAINER_IMAGE_LAYER_MATERIALIZATION_FAILURE

Missing_content_digest:
sha256:6599cadaf950a71af51aa84b85e6cdb1990287b79f8e71a78f6986b318d4c4a0

Affected_layer:
sha256:7394707b3914f5b790ab676160cf44bc8987afaf6cff498644e65dd464e5a7bf

Scientific_execution_reached:
NO

Artifact_scientific_failure_recorded:
NO

Interpretation:
The historical container image remains discoverable and its metadata
and build history are preserved, but it is not currently usable by the
host Docker/containerd stack because the image filesystem cannot be
materialized.

This is treated as an execution-environment/container-preservation
problem, not as failure of the artifact scientific code.

### Registry Manifest Verification

Registry_manifest_inspection:
PASS

Manifest_exit_code:
0

Manifest_schema:
2

Manifest_media_type:
application/vnd.docker.distribution.manifest.v2+json

Previously_missing_local_content_digest:
sha256:6599cadaf950a71af51aa84b85e6cdb1990287b79f8e71a78f6986b318d4c4a0

Digest_referenced_by_registry_manifest:
YES

Referenced_blob_size_bytes:
65693247

Interpretation:
The registry continues to expose a valid schema-v2 manifest for the
historical image, and the content digest that failed during local
materialization is explicitly referenced by that manifest.

Therefore the current evidence does not establish registry-manifest loss.
The unresolved question is whether the referenced blob remains
retrievable from the registry or whether the failure is specific to the
current Docker/containerd content store.

Scientific_execution_reached:
NO

Artifact_scientific_failure_recorded:
NO

### Registry Blob Verification

Previously_failed_blob:
sha256:6599cadaf950a71af51aa84b85e6cdb1990287b79f8e71a78f6986b318d4c4a0

Registry_blob_HTTP_status:
200

Registry_blob_content_length:
65693247

Registry_reported_digest:
sha256:6599cadaf950a71af51aa84b85e6cdb1990287b79f8e71a78f6986b318d4c4a0

Registry_blob_available:
YES

Registry_preservation_failure_established:
NO

Current_failure_attribution:
HOST_CONTAINER_RUNTIME_CONTENT_STORE

Interpretation:
The blob reported missing by the local Docker/containerd content store
is still available from the registry and its digest matches the
historical image manifest.

Therefore the failed pull/container creation is attributed to local
container-runtime state or materialization behavior rather than loss of
the historical artifact image.

Scientific_execution_reached:
NO

Artifact_failure_recorded:
NO

### L2 Local Image-State Repair Retry

Intervention:
Removed only the partially materialized local
answeror/sigr:2016-09-21 image metadata and repeated a clean pull of
the exact documented historical image tag.

Source_Code_Changed:
NO

Data_Changed:
NO

Environment_Spec_Changed:
NO

Documented_Image_Changed:
NO

Local_Runtime_State_Changed:
YES

Docker_pull_retry1_exit_code:
1

Retry_outcome:
FAIL

Observed_failure_repeated:
YES

Repeated_missing_content_digest:
sha256:6599cadaf950a71af51aa84b85e6cdb1990287b79f8e71a78f6986b318d4c4a0

Interpretation:
A clean removal and re-pull reproduced the same layer-materialization
failure. The failure is therefore not explained by stale local R11 image
metadata alone.

The referenced registry blob remains independently retrievable and the
scientific code has not been reached.

Current_failure_layer:
L2_EXECUTION_ENVIRONMENT

Current_failure_category:
DEPENDENCY

Current_failure_subtype:
MODERN_CONTAINER_RUNTIME_LEGACY_IMAGE_MATERIALIZATION_FAILURE

Artifact_scientific_failure_recorded:
NO

Scientific_execution_attempted:
NO

### Exact Local Content-Store Verification

Remote_registry_blob_available:
YES

Remote_registry_blob_HTTP_status:
200

Exact_local_blob_entry:
ABSENT

Exact_local_blob_read_exit_code:
1

Exact_local_blob_read_error:
content digest sha256:6599cadaf950a71af51aa84b85e6cdb1990287b79f8e71a78f6986b318d4c4a0 not found

Clean_pull_retry_performed:
YES

Clean_pull_retry_outcome:
FAIL

Failure_reproduced_after_local_image_removal:
YES

Current_failure_layer:
L2_EXECUTION_ENVIRONMENT

Current_failure_category:
DEPENDENCY

Current_failure_subtype:
LOCAL_CONTAINERD_CONTENT_INGESTION_FAILURE

Interpretation:
The historical image manifest and referenced blob remain available from
the remote registry, but the current Docker/containerd path fails to
retain/materialize the required blob in the local content store.

This is treated as a host/container-runtime compatibility problem.
Scientific artifact code has not yet been executed.

Scientific_execution_attempted:
NO

Artifact_scientific_failure_recorded:
NO

### Isolated Containerd Namespace Probe

Containerd_namespace:
r11audit

Isolated_pull_command_exit_code:
0

Image_metadata_present:
YES

Image_logical_size:
1.2 GiB

Containerd_image_check_status:
incomplete (1/25)

Containerd_content_present:
17.9 KiB / 1.2 GiB

Image_unpacked:
NO

Exact_required_blob_present:
NO

Interpretation:
An isolated containerd namespace successfully retrieved the historical
image manifest/config metadata, but only 1 of 25 required content
objects was available locally.

The image therefore remains incomplete and cannot yet provide a usable
root filesystem.

The successful ctr pull exit code must not be interpreted as successful
image restoration.

Scientific_execution_attempted:
NO

Artifact_scientific_failure_recorded:
NO

### L2 Historical Container Image Recovery

Intervention:
Used containerd directly in the isolated namespace r11audit with the
--local pull path to retrieve and unpack the exact documented historical
container image.

Command_path:
ctr images pull --local

Image:
docker.io/answeror/sigr:2016-09-21

Historical_image_digest:
sha256:ce9950cf24e48536d1d5e45544f22b4bb935692df51f1b9bd7bc7d76aa7bd769

Pull_exit_code:
0

Content_status_before_repair:
incomplete (1/25)

Content_status_after_repair:
complete (25/25)

Recovered_size:
1.2 GiB / 1.2 GiB

Image_unpacked:
YES

Source_Code_Changed:
NO

Data_Changed:
NO

Environment_Spec_Changed:
NO

Documented_Image_Changed:
NO

Host_Runtime_Path_Changed:
YES

Repair_type:
CONTAINER_RUNTIME_COMPATIBILITY_REPAIR

Repair_outcome:
PASS

Interpretation:
The exact historical container image remains recoverable. The previous
failures were caused by the current Docker/containerd image-ingestion
path rather than loss of the image from the registry.

Using the local containerd pull path restored all 25 required content
objects and successfully unpacked the image without modifying the
artifact or its documented image.

Scientific_execution_attempted:
NO

Artifact_scientific_failure_recorded:
NO

### Recovered Historical Container Basic Execution

Recovered_container_rootfs_executable:
YES

Recovered_container_OS:
Ubuntu 14.04.4 LTS

Recovered_container_Python:
2.7.6

Recovered_container_CUDA_symlink:
/usr/local/cuda -> cuda-7.5

Basic_container_probe:
PASS

Basic_container_probe_exit_code:
0

Interpretation:
After the container-runtime compatibility repair, the exact historical
image successfully started and executed a basic process.

This confirms that the restored image root filesystem is usable.

Scientific_execution_attempted:
NO

### Recovered Historical Software Stack

MXNet_import:
PASS

MXNet_version:
0.7.0

MXNet_module:
/mxnet/python/mxnet/__init__.py

Recovered_package_versions:
- numpy 1.8.2
- scipy 0.13.3
- scikit-learn 0.17.1
- pandas 0.18.1
- click 6.6
- logbook 1.0.0
- joblib 0.9.4

MXNet_CPU_computation:
PASS

MXNet_CPU_result:
[5. 7. 9.]

MXNet_CPU_probe_exit_code:
0

GPU_probe_API_note:
mx.context.num_gpus was unavailable in the preserved MXNet 0.7.0 API.
This API-probe error is not treated as an MXNet execution failure.

Original_documented_GPU_execution_available_on_host:
NO

Historical_software_environment_recovered:
YES

Historical_environment_CPU_executable:
YES

Historical_environment_GPU_execution_verified:
NO

L2_result:
PARTIAL

L2_summary:
The original historical container remains recoverable and executable
after a container-runtime compatibility repair. The preserved Python
2.7.6 / MXNet 0.7.0 stack successfully performs CPU computation.

However, the repository's documented scientific workflow requires the
legacy NVIDIA Docker GPU execution path, which is not available on the
current host.

No scientific experiment has yet been executed.

## L3 — Data and Model Provenance

Repository_dataset_files:
ABSENT

Repository_pretrained_checkpoints:
ABSENT

Required_external_datasets:
- CSL-HDEMG
- CapgMyo DB-b
- CapgMyo DB-c
- NinaPro DB1

Additional_documented_dataset:
- CapgMyo DB-a

Documented_dataset_cache_paths:
- .cache/csl
- .cache/dbb
- .cache/dbc
- .cache/dba
- .cache/ninapro-db1

Scientific_dataset_loading_code:
PRESENT

Scientific_training_path:
PRESENT

Scientific_evaluation_path:
PRESENT

Test_requires_generated_checkpoints:
YES

Documented_direct_dataset_URLs:
- http://zju-capg.org/myo/data/ninapro-db1.zip

CapgMyo_direct_download_URL_in_repository:
NOT_IDENTIFIED

CSL_HDEMG_direct_download_URL_in_repository:
NOT_IDENTIFIED

Dataset_availability:
UNKNOWN

Pretrained_checkpoint_external_release:
NOT_IDENTIFIED

Numerical_reference_in_repository:
NOT_IDENTIFIED

L3_result:
PARTIAL_PENDING_AVAILABILITY_CHECK

### NinaPro DB1 Availability Check

Documented_prepared_dataset_URL:
http://zju-capg.org/myo/data/ninapro-db1.zip

Documented_URL_status:
UNAVAILABLE

Documented_URL_failure:
DNS_HOSTNAME_RESOLUTION_FAILURE

Curl_exit_code:
6

Dataset_itself_unavailable:
NO

Current_official_raw_dataset_source:
AVAILABLE

Current_official_source:
NinaPro official DB1 website

Current_official_dataset_form:
Raw per-subject ZIP archives

Documented_prepared_dataset_form:
Segmented MATLAB files under .cache/ninapro-db1/data

Exact_documented_prepared_bundle_recovered:
NO

Interpretation:
The repository's documented prepared NinaPro DB1 download URL no longer
resolves. This does not establish loss of the NinaPro DB1 dataset itself:
the raw DB1 dataset remains available from the current official NinaPro
website.

However, the current official distribution is not identical to the
repository's documented pre-segmented convenience bundle. Recovery of
the exact repository input layout may therefore require the documented
"prepare it by yourself" path.

Scientific_execution_attempted:
NO

### NinaPro Preparation Provenance

Prepared_input_layout_documented:
YES

Expected_layout:
.cache/ninapro-db1/data/sss/ggg/sss_ggg_ttt.mat

Expected_MAT_field:
data

Repository_raw_to_prepared_conversion_script:
NOT_IDENTIFIED

Repository_preprocessing_code:
PRESENT

Interpretation:
The repository documents the exact segmented MATLAB layout expected by
the NinaPro loader, but no executable raw-to-prepared conversion or
segmentation script was identified in the artifact.

Therefore, although the raw NinaPro DB1 dataset remains available, the
transformation needed to reconstruct the exact repository input layout
is not fully preserved as executable artifact logic.

This is treated as an L3 provenance/documentation gap rather than a
scientific execution failure.

Scientific_execution_attempted:
NO

### CapgMyo Availability Check

R11_direct_CapgMyo_download_URL:
NOT_IDENTIFIED

External_historical_CAPG_source:
http://zju-capg.org/myo/data

External_historical_source_status:
UNAVAILABLE

External_historical_source_failure:
DNS_HOSTNAME_RESOLUTION_FAILURE

Curl_exit_code:
6

CapgMyo_dataset_itself_unavailable:
NOT_ESTABLISHED

Interpretation:
The R11 repository does not provide a direct CapgMyo download URL.
An external historical CAPG distribution endpoint was identified, but
the zju-capg.org hostname currently fails DNS resolution.

This establishes degradation of the historical distribution path, not
loss of the CapgMyo dataset itself.

Scientific_execution_attempted:
NO

### CSL-HDEMG Availability Check

R11_direct_CSL_HDEMG_download_URL:
NOT_IDENTIFIED

Current_official_access_endpoint:
https://www.csl.uni-bremen.de/CorpusData/download.php?crps=cslhdemg

Current_official_endpoint_status:
AVAILABLE

HTTP_status:
200

Current_access_mechanism:
REGISTRATION_FORM_AND_EMAIL_DOWNLOAD_LINK

Anonymous_direct_dataset_URL_exposed:
NO

CSL_HDEMG_dataset_itself_unavailable:
NO

Interpretation:
The CSL-HDEMG dataset remains available through the official University
of Bremen access endpoint.

However, access currently requires submission of a registration form,
after which a direct download link is delivered by email. Therefore the
dataset remains preserved, but access is no longer an immediately
scriptable anonymous download from the repository instructions.

Scientific_execution_attempted:
NO

### L3 Summary

Data_provenance_status:
PARTIAL

Model_provenance_status:
PARTIAL

Repository_data_preservation:
ABSENT

Repository_checkpoint_preservation:
ABSENT

External_dataset_preservation:
PARTIAL

Exact_documented_input_recovery:
INCOMPLETE

L3_result:
PARTIAL

L3_summary:
The artifact preserves dataset loaders, expected filesystem layouts,
training procedures, and evaluation procedures, but does not preserve
the required datasets or trained checkpoints in the repository.

NinaPro DB1 remains externally available in raw form, while the
repository's documented prepared bundle is no longer reachable and no
raw-to-required-layout conversion script was identified.

The historical CAPG distribution endpoint for CapgMyo no longer
resolves, and exact DB-b/DB-c recovery has not yet been established.

CSL-HDEMG remains available from its official source, but current access
requires registration and delivery of a download link by email.

No scientific experiment has yet been executed.

## L4 — Experiment Execution

### A00 — Documented Test Workflow

Attempt_ID:
A00

Command:
scripts/test.sh

Start_time:
2026-08-23T14:50:45+07:00

End_time:
2026-08-23T14:50:45+07:00

Exit_code:
127

Outcome:
FAIL

Failed_Layer:
L2_EXECUTION_ENVIRONMENT

Failure_Category:
DEPENDENCY

Failure_Subtype:
LEGACY_NVIDIA_DOCKER_COMMAND_UNAVAILABLE

Observed_error:
scripts/rundocker.sh: line 3: nvidia-docker: command not found

Scientific_code_reached:
NO

Data_loading_reached:
NO

Model_loading_reached:
NO

Source_Code_Changed:
NO

Environment_Spec_Changed:
NO

Data_Changed:
NO

Command_Changed:
NO

Intervention:
NONE

Interpretation:
The repository's documented test workflow failed before the scientific
Python program was launched because it depends on the legacy
nvidia-docker command, which is unavailable on the current host.

This is an execution-environment compatibility failure, not an adamyo
source-code, dataset, or model failure.

### A01 — Container Runtime Compatibility Repair

Attempt_ID:
A01

Intervention:
Replace the unavailable legacy nvidia-docker launcher with the recovered
containerd runtime path while preserving the exact historical image.

Scientific_command:
python scripts/test.py

Exit_code:
1

Outcome:
FAIL

Failed_Layer:
L3_DATA_MODEL_PROVENANCE

Failure_Category:
DATA

Failure_Subtype:
REQUIRED_CSL_HDEMG_DATASET_NOT_PROVISIONED

Observed_error:
IOError: [Errno 2] No such file or directory:
'/code/.cache/csl/subject1/session1/gest1.mat'

Scientific_code_reached:
YES

Data_loading_reached:
YES

Model_loading_reached:
NO

Numerical_evaluation_reached:
NO

Source_Code_Changed:
NO

Environment_Spec_Changed:
NO

Data_Changed:
NO

Command_Changed:
YES

Launcher_Changed:
YES

Scientific_Command_Changed:
NO

Repair_outcome:
PASS_FOR_L2_BLOCKER

Interpretation:
The container-runtime compatibility intervention successfully bypassed
the A00 legacy nvidia-docker failure and launched the preserved
scientific Python workflow.

Execution then reached the CSL-HDEMG dataset loader and stopped because
the required external dataset was not provisioned at the repository's
expected path.

This establishes a new L3 data-provisioning blocker after successful
recovery of the L2 launcher blocker.

### L2 GPU Execution Diagnostic After A01

Diagnostic_type:
NON_SCIENTIFIC_SMOKE_TEST

Attempt_ID:
NONE

Historical_MXNet_GPU_context_creation:
PASS

Historical_MXNet_GPU_allocation:
FAIL

Observed_error:
CUDA driver version is insufficient for CUDA runtime version

MXNet_GPU_probe_exit_code:
1

Failed_Layer:
L2_EXECUTION_ENVIRONMENT

Failure_Category:
HARDWARE

Failure_Subtype:
CUDA_DRIVER_RUNTIME_INCOMPATIBILITY_OR_UNAVAILABLE_GPU_RUNTIME

Source_Code_Changed:
NO

Environment_Spec_Changed:
NO

Data_Changed:
NO

Scientific_execution_attempted:
NO

Interpretation:
The preserved MXNet 0.7.0 stack can construct an mx.gpu(0) context
object, but the first actual GPU memory allocation fails when CUDA is
invoked.

Therefore the repository's hard-coded GPU evaluation path is not
executable on the current host/runtime configuration.

This diagnostic is independent of the A01 missing-dataset blocker and
is not counted as a new scientific attempt.

### L4 Attempt-Stopping Decision

Further_artifact_preserving_attempt:
NOT_PERFORMED

Reason:
A01 successfully reached the scientific dataset-loading path but was
blocked by the required external CSL-HDEMG dataset.

An independent diagnostic also established that the preserved
MXNet 0.7.0 environment cannot perform GPU allocation on the current
host/runtime configuration.

Provisioning the large external dataset would therefore not remove the
independent GPU execution blocker.

Changing the repository's hard-coded mx.gpu(0) execution path to CPU,
substituting synthetic data, or altering the historical CUDA/MXNet
environment would constitute a scientific or environment substitution
rather than a minimal artifact-preserving compatibility repair.

Scientific_attempts_completed:
2

Last_scientific_attempt:
A01

Principal_evaluation_completed:
NO

Numerical_metrics_produced:
NO

## Final R11 Classification

Final_executability_grade:
C

Executability_interpretation:
Meaningful scientific execution was reached after a minimal
container-runtime compatibility repair, but the principal evaluation
could not be completed without unresolved external data and GPU
execution components.

Out_of_box_principal_workflow:
NO

Principal_workflow_after_minimal_non_scientific_repair:
NO

Meaningful_partial_scientific_execution:
YES

Principal_target_completed:
NO

Numerical_reproducibility_status:
NR1_NOT_ATTEMPTED

Numerical_reference_comparison_performed:
NO

Reason_for_NR1:
No reported evaluation metric was produced, so no numerical comparison
against the paper was possible.

## L5 — Preservation and Verification

Evidence_collection_complete:
YES

Raw_logs_preserved:
YES

Metadata_record_preserved:
YES

Checksum_manifest_created:
YES

Git_preservation_status:
COMMITTED

L5_result:
PRESENT

R11_summary:
R11 demonstrates a separation between preservation and executability.
The exact 2016 container image remains recoverable and its historical
Python/MXNet CPU stack remains executable, but the documented legacy
nvidia-docker launcher no longer works on the current host.

After a minimal runtime compatibility repair, the scientific evaluation
code executed and reached the CSL-HDEMG loader, where it stopped because
the required external dataset was not provisioned.

Dataset preservation is partial: CSL-HDEMG remains officially
accessible through registration, raw NinaPro DB1 remains available but
the documented prepared bundle no longer resolves, and exact CapgMyo
DB-b/DB-c recovery was not established.

The preserved MXNet environment also fails actual GPU allocation on the
current host/runtime configuration.

Final executability is therefore C and numerical reproducibility is NR1.

Evidence_commit:
b777f36

Evidence_commit_message:
Add R11 adamyo reproducibility evidence

R11_status:
CLOSED
