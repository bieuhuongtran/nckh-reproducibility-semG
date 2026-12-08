# Artifact Executability Classification

## Status A - As-Is Executable

The artifact executes successfully by following the documented
instructions without source-code modification.

Environment creation according to the explicitly documented
requirements is allowed.

---

## Status B - Executable After Environment Reconstruction

The artifact executes successfully after reconstructing or adjusting
the software environment.

Examples:

- Python version change
- dependency version adjustment
- CUDA version adjustment
- environment reconstruction

The research source code or scientific logic is not modified.

---

## Status C - Executable After Code Repair

Successful execution requires modification to source code or
configuration.

Examples:

- deprecated API replacement
- path correction
- configuration repair
- compatibility patch

Every modification must be documented.

---

## Status D - Unresolved Within Protocol Budget

Successful execution cannot be achieved within the predefined
repair budget.

Status D does NOT mean that the original scientific result is false
or that the artifact is fundamentally irreproducible.

It means only:

"Execution could not be restored under the conditions and repair
budget of this study."
