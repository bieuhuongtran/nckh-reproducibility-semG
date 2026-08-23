# Current Study Design

## Status

This document defines the current interpretation of the study design.

It clarifies terminology introduced during methodology development
without modifying the historical frozen protocol v1.0.

## Primary Sample

R01-R12

All twelve artifacts belong to the primary empirical study sample.

The study is a longitudinal execution-based audit of public
computational sEMG research artifacts spanning 2013-2025.

## Method-Development Subset

R01-R10

During the audit of these artifacts, the study methodology was developed
and refined, including:

- the five-layer reproducibility audit;
- failure attribution taxonomy;
- attempt logging;
- minimal-repair rules;
- executability classification;
- separation of executability from numerical reproducibility.

R01-R10 remain part of the primary empirical analysis.

They are not excluded from the study results.

## Prospectively Audited Cases

R11-R12

These artifacts are audited after the methodology became more stable.

They may be described as:

"prospectively audited cases under the stabilized protocol"

They must NOT be described as an independent statistical validation
cohort.

With only two such artifacts, R11-R12 are not used to claim statistical
validation of the framework.

## Correct Study Description

PRIMARY SAMPLE:
R01-R12

METHOD-DEVELOPMENT / FORMATIVE SUBSET:
R01-R10

PROSPECTIVELY AUDITED UNDER STABILIZED PROTOCOL:
R11-R12

INDEPENDENT STATISTICAL VALIDATION COHORT:
NONE

## Research Objective

The study investigates the long-term executability and computational
reproducibility of public Machine Learning research artifacts.

The study does NOT evaluate whether the scientific conclusions of the
original papers are correct or incorrect.

Instead, it asks whether publicly released research artifacts remain
usable over time and what prevents or enables their recovery.

The audit examines:

- repository availability;
- documentation;
- runtime compatibility;
- dependency aging;
- dataset and checkpoint availability;
- execution of the original scientific workflow;
- numerical-result comparison when an eligible reference exists;
- failure causes;
- repair interventions;
- recovery effort;
- preservation quality.

## Core Distinction

Repository available
!=
Code executable
!=
Scientific workflow executable
!=
Published numerical result reproduced
!=
Artifact well preserved
!=
Artifact easy to recover

Each claim requires separate evidence.

## Statistical Interpretation

Because the primary sample contains twelve artifacts, the study focuses
on:

- descriptive empirical analysis;
- counts and proportions;
- repair burden;
- failure mechanisms;
- artifact-level and component-level case analysis;
- exploratory longitudinal patterns.

The study does not claim that the sample statistically represents the
entire Machine Learning literature.

Artifact age may be analyzed as an exploratory factor, but causal claims
must not be made from this sample alone.

## Official Sampling Source

The official artifact list is:

audit/FINAL_SAMPLE.md

Artifacts must not be removed or replaced merely because they are
difficult to install, fail to execute, require obsolete dependencies, or
produce unfavorable reproduction outcomes.

Failure is study data.
