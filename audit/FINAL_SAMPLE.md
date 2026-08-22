# Final Experimental Sample

## 1. Nhóm đang nghiên cứu gì?

Nhóm nghiên cứu **khả năng thực thi và tái lập lâu dài của các public Machine Learning research artifacts**.

Hiểu đơn giản:

> Một bài báo có public code hôm nay chưa chắc vài năm sau code đó vẫn chạy được.

Nhóm sẽ kiểm tra:

- repository còn tồn tại không;
- README có còn đủ để chạy không;
- Python / MATLAB / framework có còn tương thích không;
- dependency có bị lỗi thời không;
- dataset và checkpoint còn tải được không;
- chạy theo hướng dẫn gốc có thành công không;
- nếu thất bại thì nguyên nhân là gì;
- cần bao nhiêu thay đổi và bao nhiêu thời gian để khôi phục.

Nhóm **không đánh giá paper đúng hay sai**.

Mục tiêu là nghiên cứu độ bền và khả năng tái lập của research artifact theo thời gian.

---

# 2. Danh sách bài nghiên cứu chính

## R09 — 2013

### BioPatRec: A Modular Research Platform for the Control of Artificial Limbs Based on Pattern Recognition Algorithms

**Venue:** Source Code for Biology and Medicine

**Paper:**  
https://pmc.ncbi.nlm.nih.gov/articles/PMC3669028/

**DOI:**  
https://doi.org/10.1186/1751-0473-8-11

**Source code:**  
https://github.com/biopatrec/biopatrec

**Công nghệ chính:** MATLAB

**Nội dung:**  
BioPatRec là nền tảng open-source cho xử lý tín hiệu myoelectric/EMG, feature extraction, pattern recognition và điều khiển chi giả.

**Lý do chọn:**  
Đây là artifact rất cũ từ năm 2013, phù hợp để kiểm tra một research software còn có thể được cài đặt và sử dụng sau hơn 10 năm hay không.

---

## R10 — 2016

### Hyperdimensional Biosignal Processing: A Case Study for EMG-Based Hand Gesture Recognition

**Venue:** IEEE International Conference on Rebooting Computing (ICRC)

**Paper / DOI:**  
https://doi.org/10.1109/ICRC.2016.7738683

**Source code:**  
https://github.com/abbas-rahimi/HDC-EMG

**Công nghệ chính:** MATLAB

**Nội dung:**  
Paper sử dụng Hyperdimensional Computing để nhận dạng hand gesture từ tín hiệu EMG.

**Lý do chọn:**  
Repository có implementation, dataset và scripts liên quan đến kết quả của paper, rất phù hợp để kiểm tra khả năng reproduction của artifact cũ.

---

## R11 — 2017

### Surface EMG-Based Inter-Session Gesture Recognition Enhanced by Deep Domain Adaptation

**Venue:** Sensors

**Paper:**  
https://www.mdpi.com/1424-8220/17/3/458

**DOI:**  
https://doi.org/10.3390/s17030458

**Source code:**  
https://github.com/Answeror/adamyo

**Công nghệ chính:**

- Python
- MXNet
- Docker
- NVIDIA Docker

**Nội dung:**  
Paper sử dụng deep domain adaptation để cải thiện khả năng nhận dạng sEMG giữa các recording session khác nhau.

**Lý do chọn:**  
Artifact sử dụng software stack khá cũ, nên rất phù hợp để nghiên cứu dependency và environment drift.

---

## R12 — 2018

### A Novel Attention-Based Hybrid CNN-RNN Architecture for sEMG-Based Gesture Recognition

**Venue:** PLOS ONE

**Paper:**  
https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0206049

**DOI:**  
https://doi.org/10.1371/journal.pone.0206049

**Source code:**  
https://github.com/yudeshui/sEMG-based-temporal-relationship-learning

**Công nghệ chính:**

- Python
- CNN
- RNN
- Attention
- Docker

**Nội dung:**  
Paper kết hợp CNN, RNN và attention để học đặc trưng không gian và thời gian của tín hiệu sEMG.

**Lý do chọn:**  
Artifact đại diện cho giai đoạn deep learning sEMG tương đối sớm và giúp so sánh với các PyTorch artifact hiện đại hơn.
---

## R01 — 2019

### Surface Electromyography-Based Gesture Recognition by Multi-View Deep Learning

**Venue:** IEEE Transactions on Biomedical Engineering

**Paper:**  
https://pubmed.ncbi.nlm.nih.gov/30762526/

**DOI:**  
https://doi.org/10.1109/TBME.2019.2899222

**Source code:**  
https://github.com/computer-animation-perception-group/sEMG-based-mvcnn

**Công nghệ chính:**

- Python
- Deep Learning
- CNN
- Docker
- NVIDIA Docker

**Nội dung:**  
Paper sử dụng nhiều cách biểu diễn khác nhau của tín hiệu sEMG và kết hợp chúng bằng deep learning để nhận dạng gesture.

**Lý do chọn:**  
Đây là public deep-learning artifact từ năm 2019, phù hợp để kiểm tra khả năng chạy lại một Docker/DL stack sau nhiều năm.

---

## R02 — 2019

### Domain Adaptation for sEMG-Based Gesture Recognition with Recurrent Neural Networks

**Venue:** International Joint Conference on Neural Networks (IJCNN)

**Paper:**  
https://arxiv.org/abs/1901.06958

**DOI:**  
https://doi.org/10.1109/IJCNN.2019.8852018

**Source code:**  
https://github.com/ketyi/2SRNN

**Công nghệ chính:**

- Python
- RNN
- Domain Adaptation

**Nội dung:**  
Paper nghiên cứu domain adaptation cho sEMG khi dữ liệu thay đổi giữa các recording session và giữa các subject.

**Lý do chọn:**  
Đây là một research artifact tương đối cũ với pipeline RNN/domain adaptation, thích hợp để audit dependency, environment và execution instructions.

---

## R03 — 2020

### Interpreting Deep Learning Features for Myoelectric Control: A Comparison With Handcrafted Features

**Venue:** Frontiers in Bioengineering and Biotechnology

**Paper:**  
https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2020.00158/full

**DOI:**  
https://doi.org/10.3389/fbioe.2020.00158

**Source code:**  
https://github.com/UlysseCoteAllard/sEMG_handCraftedVsLearnedFeatures

**Công nghệ chính:**

- Python
- PyTorch
- CNN
- ADANN

**Nội dung:**  
Paper so sánh các feature được học bằng deep learning với handcrafted EMG features và nghiên cứu khả năng generalization giữa các subject.

**Lý do chọn:**  
Paper có public code và dữ liệu liên quan, nên phù hợp để kiểm tra mức độ đầy đủ của một research artifact năm 2020.

---

## R05 — 2020

### On the Metrics and Adaptation Methods for Domain Divergences of sEMG-Based Gesture Recognition

**Venue:** BIOSIGNALS / BIOSTEC

**Paper:**  
https://www.scitepress.org/PublishedPapers/2020/93695/

**DOI:**  
https://doi.org/10.5220/0009369501210132

**Source code:**  
https://github.com/ketyi/Deep-2SRNN

**Công nghệ chính:**

- Python
- Recurrent Neural Networks
- Domain Adaptation

**Nội dung:**  
Paper nghiên cứu cách đo domain divergence và các phương pháp adaptation cho sEMG gesture recognition.

**Lý do chọn:**  
Artifact này giúp nhóm so sánh với R02 và quan sát sự thay đổi của cùng một dòng nghiên cứu qua nhiều publication.

---

## R04 — 2021

### A Transferable Adaptive Domain Adversarial Neural Network for Virtual Reality Augmented EMG-Based Gesture Recognition

**Venue:** IEEE Transactions on Neural Systems and Rehabilitation Engineering

**Paper:**  
https://arxiv.org/abs/1912.09380

**DOI:**  
https://doi.org/10.1109/TNSRE.2021.3059741

**Source code:**  
https://github.com/UlysseCoteAllard/LongTermEMG

**Công nghệ chính:**

- Python
- PyTorch
- Domain Adversarial Learning
- Long-term EMG

**Nội dung:**  
Paper nghiên cứu gesture recognition khi tín hiệu EMG thay đổi qua nhiều ngày/session và cách giảm nhu cầu recalibration.

**Lý do chọn:**  
Artifact này nằm giữa thế hệ deep-learning cũ và các PyTorch artifact hiện đại hơn, rất phù hợp để so sánh khả năng duy trì software theo thời gian.

---

## R06 — 2023

### Robust Long-Term Hand Grasp Recognition With Raw Electromyographic Signals Using Multidimensional Uncertainty-Aware Models

**Venue:** IEEE Transactions on Neural Systems and Rehabilitation Engineering

**Paper:**  
https://openaccess.city.ac.uk/id/eprint/29803/

**DOI:**  
https://doi.org/10.1109/TNSRE.2023.3236982

**Source code:**  
https://github.com/YuzhouLin/3dECNN-NinaProDB6

**Dataset chính:** NinaPro DB6

**Công nghệ chính:**

- Python
- PyTorch
- CNN
- Uncertainty-aware learning

**Nội dung:**  
Paper nghiên cứu khả năng nhận dạng hand grasp ổn định trong thời gian dài từ raw EMG.

**Lý do chọn:**  
Đây là artifact tương đối mới, giúp tạo cầu nối giữa các repo cũ và các artifact hiện đại từ 2024–2025.

---

## R07 — 2024

### emg2pose: A Large and Diverse Benchmark for Surface Electromyographic Hand Pose Estimation

**Venue:** NeurIPS 2024 — Datasets and Benchmarks Track

**Paper:**  
https://proceedings.neurips.cc/paper_files/paper/2024/hash/64f8884f6ba3d9ace5bb647c4f917896-Abstract-Datasets_and_Benchmarks_Track.html

**arXiv:**  
https://arxiv.org/abs/2412.02725

**Source code:**  
https://github.com/facebookresearch/emg2pose

**Công nghệ chính:**

- Python
- PyTorch
- PyTorch Lightning
- Hydra

**Nội dung:**  
Paper giới thiệu một benchmark lớn cho bài toán dự đoán hand pose trực tiếp từ wrist surface EMG.

**Lý do chọn:**  
Đây là modern research artifact với environment, code, dataset, config và pretrained model tương đối rõ ràng.

Artifact này sẽ là một mốc đối chiếu quan trọng với các repo cũ.

---

## R08 — 2025

### A Generic Non-Invasive Neuromotor Interface for Human-Computer Interaction

**Venue:** Nature

**Paper:**  
https://www.nature.com/articles/s41586-025-09255-w

**DOI:**  
https://doi.org/10.1038/s41586-025-09255-w

**Source code:**  
https://github.com/facebookresearch/generic-neuromotor-interface

**Công nghệ chính:**

- Python
- PyTorch
- Hydra
- PyTorch Lightning

**Các task chính:**

- discrete gesture recognition;
- handwriting;
- wrist control.

**Nội dung:**  
Paper nghiên cứu generic neuromotor models từ wrist sEMG có khả năng generalize sang người dùng mới.

**Lý do chọn:**  
Đây là artifact mới nhất trong sample và đại diện cho cách đóng gói research artifact hiện đại.

---

# 3. Timeline của sample

```text
2013  R09  BioPatRec
  |
2016  R10  HDC-EMG
  |
2017  R11  ADAMYO
  |
2018  R12  Attention CNN-RNN
  |
2019  R01  Multi-View Deep Learning
2019  R02  2SRNN
  |
2020  R03  Handcrafted vs Learned Features
2020  R05  Deep-2SRNN
  |
2021  R04  LongTermEMG / TADANN
  |
2023  R06  3dECNN
  |
2024  R07  emg2pose
  |
2025  R08  Generic Neuromotor Interface
