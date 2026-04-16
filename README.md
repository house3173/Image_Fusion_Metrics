# 📊 Image Fusion Metrics (Python & MATLAB)

---

## 📁 1. Cấu trúc thư mục

```
ImageFusionMetrics/
│
├── metric_matlab/
│   ├── Chen.m
│   ├── ChenBlum.m
│   ├── NCIE.m
│   └── ...
│
├── test_image/
│   ├── MRI/
│   ├── Y/                  # Kênh Y của ảnh PET
│   └── Methods/
│       ├── SwinFusion/
│       ├── ...
│
├── metric.py              # Cài đặt các metric cơ bản
├── eval_one_image.py      # Đánh giá 1 cặp ảnh
├── evaluate.py            # Đánh giá toàn bộ dataset & nhiều method
└── README.md
```

### 🔍 Mô tả chi tiết

- **metric_matlab/**  
  Chứa các metric phức tạp được cài đặt bằng MATLAB:
  - Chen
  - ChenBlum
  - NCIE  
  → Được gọi từ Python thông qua `matlab.engine`

- **test_image/**  
  - MRI/: ảnh MRI  
  - Y/: kênh Y (luminance) của ảnh PET  
  - Methods/: chứa kết quả fused từ các phương pháp (vd: SwinFusion)

- **metric.py**  
  - Cài đặt các metric cơ bản (EN, MI, SSIM, …)  
  - Wrapper gọi MATLAB cho các metric nâng cao  

- **eval_one_image.py**  
  - Đánh giá toàn bộ metric cho 1 cặp ảnh  

- **evaluate.py**  
  - Đánh giá toàn bộ dataset  
  - So sánh nhiều phương pháp fusion  

- **eval_one_image_non_matlab.py**  
  - Đánh giá toàn bộ metric cho 1 cặp ảnh (bỏ qua các chỉ số dựa trên Matlab gồm NCIE, Chen, ChenBlum)

- **evaluate_non_matlab.py**  
  - Đánh giá toàn bộ dataset  
  - So sánh nhiều phương pháp fusion (bỏ qua các chỉ số dựa trên Matlab gồm NCIE, Chen, ChenBlum)
---

## 📏 2. Các chỉ số đánh giá

### 🔹 Entropy & Information Theory

- EN (Entropy): Đo lượng thông tin trong ảnh; cao hơn → nhiều thông tin hơn.  
- MI (Mutual Information): Đo lượng thông tin chung giữa ảnh fused và ảnh nguồn.  
- FMI (Feature Mutual Information): MI trên đặc trưng (edge, DCT, wavelet).  
- NCIE (Nonlinear Correlation Information Entropy): Đo phụ thuộc phi tuyến giữa các ảnh.  

### 🔹 Image Quality

- SF (Spatial Frequency): Đo mức độ chi tiết không gian.  
- AG (Average Gradient): Độ sắc nét cạnh trung bình.  
- SD (Standard Deviation): Độ tương phản ảnh.  
- MLI (Mean Light Intensity): Độ sáng trung bình.  

### 🔹 Edge Preservation

- Qabf (Edge Preservation Index): Mức độ bảo toàn cạnh.  
- Nabf (Noise Added by Fusion): Lượng nhiễu thêm vào.  

### 🔹 Structural Similarity

- SSIM (Structural Similarity Index Measure): Độ giống cấu trúc.  
- MS-SSIM (Multi-Scale SSIM): SSIM đa tỉ lệ.  

### 🔹 Correlation-based

- CC (Correlation Coefficient): Tương quan tuyến tính.  
- SCD (Sum of Correlations of Differences): Tương quan phần khác biệt.  

### 🔹 Human Visual System

- VIF (Visual Information Fidelity): Thông tin thị giác giữ lại.  
- VIFF (Visual Information Fidelity for Fusion): VIF cho fusion.  
- Chen (Chen’s Metric): Metric dựa trên HVS.  
- ChenBlum (Chen-Blum Metric): Phiên bản cải tiến của Chen.  

### 🔹 Error-based

- MSE (Mean Squared Error): Sai số bình phương trung bình.  
- PSNR (Peak Signal-to-Noise Ratio): Tỉ lệ tín hiệu/nhiễu.  

---

## ▶️ 3. Cách chạy

### 🔧 Yêu cầu

Hiện tại nếu cần các chỉ số Chen, ChenBlum và NCIE thì hãy cài thư viện này. Nếu không thì bỏ qua.

```bash
pip install matlabengine
```

⚠️ Cần cài MATLAB (khuyến nghị R2019+)

---

### ▶️ Chạy

#### Đánh giá 1 ảnh

```bash
python eval_one_image.py
python eval_one_image_non_matlab.py
```

#### Đánh giá toàn bộ dataset

```bash
python evaluate.py
python evaluate_non_matlab.py
```

---

## ⚠️ Lưu ý

- Cần chỉnh sửa đường dẫn trong:
  - eval_one_image.py  / eval_one_image_non_matlab.py
  - evaluate.py  / evaluate_non_matlab.py
- Đảm bảo cấu trúc thư mục đúng  

---
