# Artifact Repair Protocol

## Maximum Repair Budget

Maximum active repair time per artifact:

120 minutes.

The repair timer starts after the first failed execution attempt.

---

# Allowed Interventions

The following interventions are allowed:

- Change Python version.
- Change dependency versions.
- Reconstruct Conda or virtual environments.
- Install missing dependencies.
- Correct filesystem paths.
- Correct configuration paths.
- Apply minimal API compatibility fixes.
- Replace a dead download URL only when the same official artifact
  can be reliably identified.

---

# Required Logging

Every intervention must record:

1. Timestamp
2. Command executed
3. Original error
4. Intervention performed
5. Reason for the intervention
6. Result after intervention

---

# Forbidden Interventions

Do not:

- redesign the original algorithm;
- replace the original model with a different implementation;
- change scientific hyperparameters merely to obtain a successful run;
- silently change the dataset;
- silently change preprocessing;
- hide unsuccessful attempts;
- exceed the repair budget without recording the artifact as unresolved.

---

# Stop Conditions

The repair attempt must stop when:

1. Active repair time exceeds 120 minutes;
2. Required private data are unavailable;
3. A mandatory proprietary dependency cannot be obtained;
4. The original experimental path cannot be identified reliably.
