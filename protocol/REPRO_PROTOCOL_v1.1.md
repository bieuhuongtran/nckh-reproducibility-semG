# Computational Reproducibility Protocol v1.1

Status: CURRENT STUDY PROTOCOL
Supersedes: REPRO_PROTOCOL_v1.0 for cohort terminology and study-design interpretation
Domain: Public computational sEMG / neuromotor Machine Learning research artifacts

---

# 1. Mục tiêu nghiên cứu

Nghiên cứu đánh giá khả năng thực thi và tái lập lâu dài của các public
Machine Learning research artifacts trong lĩnh vực sEMG / neuromotor
computing.

Câu hỏi trung tâm không phải là:

> Paper có đúng hay sai?

Mà là:

> Một research artifact được công khai tại thời điểm xuất bản còn có thể
> được cài đặt, thực thi và sử dụng để khôi phục scientific workflow sau
> nhiều năm hay không?

Nghiên cứu tập trung vào:

- repository còn tồn tại hay không;
- source code có còn xác định được hay không;
- README và hướng dẫn thực thi có còn đủ hay không;
- runtime và dependency có còn tương thích hay không;
- dataset, pretrained model và checkpoint có còn truy cập được hay không;
- workflow khoa học có còn chạy được hay không;
- kết quả số được công bố có thể được so sánh lại hay không;
- nguyên nhân của failure;
- mức độ repair cần thiết để phục hồi artifact;
- ảnh hưởng của software aging và preservation choices.

Nghiên cứu KHÔNG đánh giá tính đúng/sai của kết luận khoa học trong paper.

---

# 2. Thiết kế nghiên cứu

Đây là một:

> retrospective longitudinal empirical audit of public research artifacts

với deep execution-based case analysis.

Nghiên cứu không coi repository chỉ đơn giản là:

REPRODUCIBLE / NOT REPRODUCIBLE

Mỗi artifact được audit theo 5 lớp:

L1 — Code Identity

L2 — Execution Environment

L3 — Data and Model Provenance

L4 — Experiment Execution

L5 — Preservation and Verification

Sau đó mới tổng hợp final executability class.

Numerical reproducibility được đánh giá riêng và KHÔNG được suy ra tự
động từ executability.

---

# 3. Final Sample

Primary study sample gồm 12 artifacts:

R01–R12.

Các artifact trải từ năm 2013 đến 2025 và đại diện cho nhiều thế hệ
research software:

- legacy MATLAB research software;
- MATLAB MEX binaries;
- early deep-learning frameworks;
- Docker / NVIDIA Docker;
- recurrent neural networks;
- early PyTorch;
- modern PyTorch / Lightning / Hydra research artifacts.

Danh sách artifact chính thức được quản lý tại:

audit/FINAL_SAMPLE.md

FINAL_SAMPLE.md là sampling frame chính của nghiên cứu.

Không thay artifact chỉ vì:

- repository khó cài;
- dependency quá cũ;
- dataset lớn;
- execution thất bại;
- numerical result không khớp;
- artifact có final class thấp.

Failure là dữ liệu nghiên cứu, không phải lý do để loại artifact.

---

# 4. Method-development history

Trong quá trình audit R01–R10, nhóm đã phát triển và tinh chỉnh:

- five-layer audit;
- failure taxonomy;
- attempt logging;
- minimal-repair rules;
- executability classification;
- numerical-reproducibility distinction.

Do đó R01–R10 có thể được mô tả là:

> method-development subset

hoặc:

> formative cases

NHƯNG KHÔNG được gọi là một pilot cohort theo nghĩa rằng chúng bị loại
khỏi toàn bộ phân tích chính.

R01–R10 vẫn là thành viên đầy đủ của primary 12-artifact sample.

---

# 5. R11–R12 status

R11 và R12 được audit sau khi methodology đã được ổn định hơn.

Chúng có thể được mô tả là:

> prospectively audited cases under the frozen protocol

R11–R12 KHÔNG được gọi là:

> validation cohort

theo nghĩa statistical validation cohort.

Lý do:

Validation subset chỉ gồm 2 artifacts, không đủ để được trình bày như một
cohort độc lập dùng để kiểm định hoặc xác nhận thống kê các hypothesis.

Do đó:

PRIMARY SAMPLE = R01–R12

METHOD-DEVELOPMENT SUBSET = R01–R10

PROSPECTIVELY AUDITED CASES = R11–R12

Không có independent statistical validation cohort trong nghiên cứu hiện
tại.

---

# 6. Unit of Analysis

Primary unit:

one public computational research artifact associated with a scientific
publication.

Secondary units:

- workflow;
- experiment;
- benchmark;
- model;
- computational component;
- reported numerical result.

Một repository có thể chứa nhiều component với reproducibility status
khác nhau.

Ví dụ:

Artifact
├── Component A → executable
└── Component B → blocked

Vì vậy final repository-level classification không thay thế
component-level analysis.

---

# 7. Research Questions

## RQ1

To what extent do public sEMG research artifacts remain computationally
executable years after publication?

## RQ2

At which reproducibility layers and failure categories do execution
problems occur?

## RQ3

To what extent can failed artifacts be restored using minimal
compatibility repair without changing scientific source semantics,
scientific data, or experimental meaning?

## RQ4

Does successful execution imply reproduction of reported numerical
results?

## RQ5

Can reproducibility differ between components or workflows within the
same research artifact?

## RQ6

How much repair effort is required to restore aging research artifacts?

## RQ7

What preservation characteristics appear to distinguish artifacts that
remain executable from those requiring substantial recovery work?

---

# 8. Analytical position

Với N = 12, nghiên cứu KHÔNG tuyên bố sample đại diện thống kê cho toàn
bộ Machine Learning literature.

Nghiên cứu tập trung vào:

- descriptive empirical evidence;
- execution outcomes;
- failure mechanisms;
- repair burden;
- component-level analysis;
- longitudinal patterns;
- detailed reproducibility case studies.

Không đưa ra causal claim như:

> artifact cũ chắc chắn kém reproducible hơn artifact mới.

Artifact age được phân tích như một exploratory factor.

---

# 9. Inclusion Criteria

Artifact được đưa vào sample khi:

1. liên quan trực tiếp đến một scientific publication hoặc scientific
   research project xác định được;

2. sEMG, EMG, myoelectric, neuromotor interface hoặc một computational
   biosignal problem liên quan là thành phần khoa học quan trọng;

3. public computational artifact tồn tại;

4. source code cho phép xác định ít nhất một scientific execution path;

5. artifact có thể liên kết hợp lý với publication;

6. artifact không phải duplicate của artifact khác trong sample.

---

# 10. Exclusion Criteria

Loại:

- fork hoặc mirror không có đóng góp khoa học độc lập;
- third-party reimplementation khi original-author artifact tồn tại;
- repository chỉ có figures/documents mà không có scientific execution
  path;
- repository chỉ có hardware design không liên quan computational
  experiment;
- artifact ngoài scope sEMG / neuromotor;
- duplicate release của cùng artifact trừ khi version comparison là mục
  tiêu nghiên cứu.

Mọi exclusion phải có lý do.

---

# 11. L1 — Code Identity

Record:

- repository URL;
- exact commit;
- branch;
- working-tree state;
- release/tag information;
- license;
- persistent identifier nếu có.

Status:

PRESENT
PARTIAL
ABSENT
UNKNOWN

UNKNOWN không được tự động chuyển thành ABSENT.

---

# 12. L2 — Execution Environment

Record:

- documented runtime;
- exact runtime version;
- dependency specification;
- package versions;
- operating-system assumptions;
- hardware / accelerator assumptions;
- containers;
- binary dependencies;
- compatibility runtime.

Compatibility runtime phải được ghi rõ là compatibility runtime.

Không được mô tả GNU Octave như documented MATLAB environment.

Không được mô tả modern Python reconstruction như original environment
nếu artifact không ghi như vậy.

---

# 13. L3 — Data and Model Provenance

Record:

- dataset source;
- dataset availability;
- dataset hash/version nếu có;
- preprocessing;
- train/validation/test definition;
- pretrained models;
- checkpoints;
- model version;
- config;
- seeds;
- expected numerical reference.

Dataset PRESENT không đồng nghĩa với scientific experiment reproduced.

---

# 14. L4 — Experiment Execution

Scientific executions được lưu bằng Attempt ID:

A00
A01
A02
...

Mỗi attempt record:

Attempt_ID
Command
Runtime
Input
Configuration
Outcome
Exit_Code

Nếu failure:

Failed_Layer
Failure_Category
Failure_Subtype
Intervention
Source_Code_Changed
Environment_Spec_Changed
Data_Changed
Command_Changed
Notes

Raw logs là immutable evidence.

Không sửa raw log sau khi execution.

Interpretation được ghi trong metadata riêng.

---

# 15. Attempt Rules

A00 là meaningful scientific execution attempt đầu tiên.

Không tính các hoạt động sau là attempt:

- README inspection;
- static source inspection;
- package availability check;
- dataset listing;
- download;
- checksum;
- environment inspection.

Một retry sau intervention phải nhận Attempt ID mới.

Manual interruption:

Outcome = INTERRUPTED

Không được tính là artifact failure.

Harness failure trước khi scientific code chạy:

Outcome = HARNESS_SETUP_ERROR

Không được quy cho artifact.

---

# 16. Failure Taxonomy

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

Representative subtypes:

PACKAGE_VERSION_INCOMPATIBILITY

MISSING_LEGACY_API

BINARY_RUNTIME_INCOMPATIBILITY

MATLAB_SPECIFIC_MEX_RUNTIME_INCOMPATIBILITY

INTERNAL_API_SIGNATURE_MISMATCH

MISSING_DATA

MISSING_MODEL

DISK_SPACE_EXHAUSTED

GPU_REQUIRED

RESOURCE_REQUIREMENT

UNDOCUMENTED_CONFIGURATION

HARNESS_SETUP_ERROR

Failure subtype mới có thể được thêm khi cần nhưng phải nằm dưới primary
category và được ghi rõ.

---

# 17. Minimal Repair Principle

Repair nhằm:

> restore preserved scientific behavior

không nhằm:

> improve the scientific method.

Các intervention có thể chấp nhận:

- dependency version pin;
- compatibility package;
- path repair;
- documented command correction;
- compatibility shim cho legacy runtime API;
- runtime policy action;
- stale wrapper/API correction khi semantics được bảo tồn.

Scientific modification gồm:

- thay architecture;
- thay algorithm;
- đổi labels;
- thay scientific dataset;
- thay train/test protocol;
- tuning hyperparameter để tăng performance;
- đổi decision rule để tăng accuracy;
- dùng unrelated replacement data.

Các thay đổi scientific semantics phải được ghi riêng và không được trình
bày như strict artifact-preserving reproduction.

---

# 18. Repair Stopping Rule

Dừng repair khi:

- intervention tiếp theo sẽ thay scientific semantics;
- essential dataset/model không còn;
- runtime proprietary/unavailable không thể phục hồi hợp lý;
- hardware requirement vượt study resources;
- repair chuyển thành reimplementation.

Nếu experiment chưa chạy vì resource requirement:

NOT_ATTEMPTED_RESOURCE_REQUIREMENT

không phải execution failure.

---

# 19. Final Executability Classification

A/B/C/D chỉ mô tả FINAL EXECUTABILITY.

## Class A

Principal documented scientific workflow chạy mà không cần undocumented
compatibility repair.

## Class B

Principal scientific workflow hoặc principal preserved scientific branch
chạy sau minimal non-scientific compatibility repair.

Không thay scientific source semantics hoặc scientific data.

## Class C

Một phần scientific workflow chạy được nhưng principal target workflow
không hoàn tất nếu không có scientific modification, substitution hoặc
còn unresolved component.

## Class D

Không đạt được meaningful scientific execution sau reasonable
artifact-preserving attempts.

---

# 20. Numerical Reproducibility

Numerical reproducibility là biến RIÊNG.

Không suy ra từ A/B/C/D.

Status:

NR0 — NO_REFERENCE

Không có documented numerical target cho exact tested configuration.

NR1 — NOT_ATTEMPTED

Có numerical target nhưng comparison không được thực hiện.

NR2 — COMPARED_NOT_MATCHED

Có comparison nhưng kết quả không đạt comparison criterion.

NR3 — NUMERICALLY_REPRODUCED

Kết quả đạt predefined comparison criterion.

Ngoài ra có thể dùng:

STRONG_NUMERICAL_AGREEMENT

khi reproduction rất gần published result nhưng artifact/publication
không cung cấp tolerance thích hợp để đưa ra strict NR3 claim.

---

# 21. Preservation — L5

Inspect:

- tags/releases;
- CI;
- automated tests;
- integration tests;
- environment lockfiles;
- containers;
- scripts;
- data/checkpoint hashes;
- seeds;
- DOI/persistent identifier;
- README reproduction guidance.

File có chữ "test" không tự động được tính là automated test suite.

---

# 22. Reproduction Effort / Repair Burden

Ngoài outcome cuối, mỗi artifact nên ghi khi có thể:

Initial_Attempt_Outcome

Number_of_Scientific_Attempts

Number_of_Repairs

Dependency_Repairs

Configuration_Repairs

Compatibility_Repairs

Source_Code_Modification_Count

Time_to_First_Scientific_Execution

Time_to_Final_Execution

Time_to_Numerical_Result

External_Downloads_Required

Resource_Limitation

Mục tiêu là đo:

> artifact cần bao nhiêu công sức để phục hồi

chứ không chỉ:

> cuối cùng có chạy được hay không.

Không tạo weighted repair score tùy ý nếu chưa có justification.

---

# 23. Primary Study Outcomes

Cho toàn bộ R01–R12, báo:

1. repository/code availability;
2. initial scientific executability;
3. final scientific executability;
4. A/B/C/D distribution;
5. failure-layer distribution;
6. failure-category distribution;
7. repair recovery;
8. data/model availability;
9. numerical-reference availability;
10. numerical reproduction/strong-agreement cases;
11. component-level heterogeneous outcomes;
12. repair burden;
13. preservation characteristics.

---

# 24. Statistical Analysis

Với sample 12 artifacts, analysis ưu tiên:

- counts;
- proportions;
- medians;
- ranges;
- exact confidence intervals khi thích hợp;
- artifact-level tables;
- component-level comparisons;
- detailed case studies.

Không đặt trọng tâm vào null-hypothesis significance testing.

Artifact age có thể được phân tích exploratory với:

- number of repairs;
- initial executability;
- final executability;
- preservation characteristics.

Không overclaim generalization hoặc causality.

---

# 25. Bias Control

FINAL_SAMPLE.md là sample cố định.

Không loại artifact sau khi thấy failure.

Không thay artifact vì reproduction khó.

Raw execution logs không được chỉnh sửa.

Failure và repair được ghi riêng.

Methodological decisions phát triển trong R01–R10 phải được công khai
trong reporting.

R11–R12 được audit dưới methodology đã ổn định hơn, nhưng không được
trình bày như independent statistical validation cohort.

---

# 26. Evidence Preservation

Cho mỗi artifact lưu:

metadata/<ID>/<ID>_RECORD.md

logs/<ID>/

metadata/<ID>/environment_snapshot/

external/<ID>/ nếu có compatibility material

Evidence gồm:

- exact commit;
- exact commands;
- runtime versions;
- exit codes;
- hashes;
- attempts;
- failures;
- repairs;
- numerical outputs;
- final classification.

Evidence phải được commit trước environment cleanup.

---

# 27. Reporting Principle

Các câu sau KHÔNG đồng nghĩa:

"The repository is available."

"The code executes."

"The scientific workflow executes."

"The published numerical result is reproduced."

"The artifact is well preserved."

"The artifact is easy to recover."

Mỗi statement phải được hỗ trợ bởi evidence riêng.

---

# 28. Current Study Terminology

Use:

PRIMARY SAMPLE:
R01–R12

METHOD-DEVELOPMENT / FORMATIVE SUBSET:
R01–R10

PROSPECTIVELY AUDITED UNDER STABILIZED PROTOCOL:
R11–R12

Do NOT use:

VALIDATION COHORT = R11–R12

Do NOT claim:

R11–R12 statistically validate the framework.

The study is a 12-artifact longitudinal empirical audit with deep
execution-based reproducibility analysis.
