# Five-Layer Reproducibility Audit Schema — v1

## Layer 1 — Code Identity
Indicators:
- Repository URL identifiable
- Repository accessible
- Exact commit identifiable
- Commit resolvable
- License available
- Release/tag available
- Persistent archive or identifier available

## Layer 2 — Execution Environment
Indicators:
- Environment specification available
- Python version specified
- Dependency versions specified
- Framework version specified
- CUDA/runtime requirements specified
- Installation instructions available
- Environment can be reconstructed

## Layer 3 — Data and Model Provenance
Indicators:
- Dataset identified
- Dataset version/source identified
- Dataset accessible
- Train/validation/test split documented
- Pretrained model/checkpoint identified
- Model weights accessible
- Data/model provenance traceable

## Layer 4 — Experiment Execution
Indicators:
- Training command available
- Evaluation command available
- Configuration available
- Random seed specified
- Hyperparameters specified
- Evaluation procedure documented
- Executed result can be mapped to reported result

## Layer 5 — Preservation and Verification
Indicators:
- Release/archive available
- DOI/SWHID/persistent identifier available
- CI available
- Automated tests available
- Reproduction tests available
- Repository still maintained or status documented

## Indicator Status
PRESENT   = evidence is complete and usable
PARTIAL   = evidence exists but is incomplete
ABSENT    = expected evidence is not provided
UNKNOWN   = could not be determined

## Failure Attribution
Failed_Layer:
L1_CODE_IDENTITY
L2_EXECUTION_ENVIRONMENT
L3_DATA_MODEL_PROVENANCE
L4_EXPERIMENT_EXECUTION
L5_PRESERVATION_VERIFICATION

Failure_Category:
DEPENDENCY
CONFIGURATION
DATA
MODEL
CODE
HARDWARE
DOCUMENTATION
NETWORK
OTHER

## Repair Tracking
For every execution attempt record:
- Artifact_ID
- Attempt_ID
- Timestamp
- Failed_Layer
- Failure_Category
- Failure_Subtype
- Intervention
- Source_Code_Changed
- Environment_Spec_Changed
- Data_Changed
- Command_Changed
- Exit_Code
- Outcome
- Notes

Raw execution logs must not be retroactively modified.
Classification metadata is stored separately from raw logs.
