# 🌾 Prediksi Hasil Panen Padi di Madura

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

Aplikasi web interaktif untuk memprediksi hasil panen padi di wilayah Madura menggunakan metode **Double Exponential Smoothing (DES)** dan **Support Vector Regression (SVR)** yang dioptimasi dengan **Particle Swarm Optimization (PSO)**.

## 📋 Daftar Isi

- [Tentang Project](#tentang-project)
- [Fitur Utama](#fitur-utama)
- [Teknologi yang Digunakan](#teknologi-yang-digunakan)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Struktur Project](#struktur-project)
- [Model Machine Learning](#model-machine-learning)
- [Dataset](#dataset)
- [Screenshots](#screenshots)
- [Kontributor](#kontributor)
- [Lisensi](#lisensi)

## 🎯 Tentang Project

Aplikasi ini dikembangkan untuk membantu petani dan stakeholder pertanian di Madura dalam memprediksi hasil panen padi berdasarkan data historis dan berbagai faktor yang mempengaruhi produktivitas. Sistem ini menggunakan pendekatan **Data Science** dan **Machine Learning** untuk memberikan prediksi yang akurat.

### Wilayah Cakupan
- **Kabupaten Bangkalan** (18 Kecamatan)
- **Kabupaten Sampang** (14 Kecamatan)
- **Kabupaten Pamekasan** (13 Kecamatan)
- **Kabupaten Sumenep** (27 Kecamatan)

## ✨ Fitur Utama

### 1. 📤 Upload dan Preprocessing Data
- Upload file CSV dengan data panen padi
- Deteksi otomatis format angka Indonesia
- Visualisasi cuplikan data
- Informasi statistik dataset

### 2. 🔧 Imputasi Missing Value
- Deteksi otomatis missing values
- Multiple metode imputasi:
  - **Mean** (rata-rata)
  - **Median** (nilai tengah)
  - **Forward Fill** (isi dengan nilai sebelumnya)
  - **Backward Fill** (isi dengan nilai sesudahnya)
- Visualisasi sebelum dan sesudah imputasi

### 3. ✂️ Split Data
- Pembagian data training dan testing
- Multiple metode split:
  - **Train-Test Split** (80:20, 70:30, 60:40)
  - **Per Tahun** (pilih tahun untuk testing)
  - **Per Wilayah** (pilih kabupaten/kecamatan untuk testing)
- Normalisasi data (optional)

### 4. 🤖 Model Prediksi

#### Model yang Tersedia:
1. **DES (Double Exponential Smoothing)**
   - Model time series klasik
   - Cocok untuk data dengan trend

2. **DES-PSO**
   - DES dengan optimasi parameter menggunakan PSO
   - Parameter yang dioptimasi: alpha dan beta

3. **SVR (Support Vector Regression)**
   - Model machine learning berbasis kernel
   - Kernel: RBF (Radial Basis Function)

4. **SVR-PSO** ⭐ (Recommended)
   - SVR dengan optimasi parameter menggunakan PSO
   - Parameter yang dioptimasi: C, epsilon, gamma
   - Training per region (kabupaten-kecamatan)
   - Akurasi tinggi dengan MAPE rendah

#### Fitur Training:
- Custom hyperparameter PSO (n_particles, n_iter, w, c1, c2)
- Training progress visualization
- Evaluasi per kecamatan
- Auto-save model (format .pkl)

### 5. 📊 Hasil Prediksi
- Visualisasi hasil prediksi vs aktual
- Metrik evaluasi:
  - **MAPE** (Mean Absolute Percentage Error)
  - **RMSE** (Root Mean Squared Error)
- Tabel detail hasil per tahun/wilayah
- Export hasil ke CSV

### 6. 🎯 Prediksi Manual
- Input manual nilai fitur untuk prediksi
- Pilih kabupaten dan kecamatan
- Prediksi langsung menggunakan model terlatih
- Hasil dalam format Indonesia (12.340,16)
- Validasi hasil otomatis

## 🛠️ Teknologi yang Digunakan

### Backend & Machine Learning
- **Python 3.8+**
- **scikit-learn** - Machine learning algorithms
- **numpy** - Numerical computing
- **pandas** - Data manipulation

### Frontend & Visualization
- **Streamlit** - Web framework
- **matplotlib** - Data visualization
- **plotly** - Interactive charts

### Data Processing
- **StandardScaler** - Data normalization
- **SimpleImputer** - Missing value handling

## 📦 Instalasi

### Prerequisites
- Python 3.8 atau lebih tinggi
- pip (Python package installer)
- Git (optional)

### Langkah Instalasi

1. **Clone repository**
```bash
git clone https://github.com/username/prediksi-padi-madura.git
cd prediksi-padi-madura
```

2. **Buat virtual environment (recommended)**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Jalankan aplikasi**
```bash
streamlit run app.py
```

5. **Buka browser**
```
http://localhost:8501
```

## 🚀 Cara Penggunaan

### Quick Start Guide

#### 1. Persiapan Data
```
Format CSV dengan kolom:
- kabupaten
- Kecamatan
- Tahun
- Luas_Tanam
- Luas_Panen
- Produktivitas
- luas_sawah
- Produksi
```

#### 2. Workflow Lengkap

**Step 1: Upload Data**
- Klik menu "📤 Upload Data"
- Upload file CSV Anda
- Periksa cuplikan data yang muncul

**Step 2: Imputasi Missing Value**
- Klik menu "🔧 Imputasi Missing Value"
- Pilih metode imputasi (Mean/Median/Forward/Backward)
- Klik tombol "Terapkan Imputasi"

**Step 3: Split Data**
- Klik menu "✂️ Split Data"
- Pilih metode split (Train-Test/Per Tahun/Per Wilayah)
- Tentukan proporsi atau pilih tahun/wilayah testing
- (Optional) Aktifkan normalisasi data
- Klik "Split Data"

**Step 4: Training Model**
- Klik menu "🤖 Model Prediksi"
- Pilih model (DES, DES-PSO, SVR, atau SVR-PSO)
- Atur hyperparameter (optional)
- Klik "🚀 Train Model"
- Tunggu hingga training selesai

**Step 5: Lihat Hasil**
- Klik menu "📊 Hasil Prediksi"
- Pilih model yang sudah dilatih
- Analisis grafik dan tabel hasil
- Download hasil (optional)

**Step 6: Prediksi Manual**
- Klik menu "🎯 Prediksi Manual"
- Pilih kabupaten dan kecamatan
- Input nilai fitur (Luas Tanam, Luas Panen, dll)
- Klik "🚀 Prediksi Hasil Panen"
- Lihat hasil prediksi

### Contoh Data Input (Prediksi Manual)

**Bangkalan - Arosbaya (2024):**
```
Tahun: 2024
Luas Tanam: 3.313 Ha
Luas Panen: 3.169 Ha
Produktivitas: 3,91 Ton/Ha
Luas Sawah: 2.131 Ha
→ Prediksi: ~12.340,16 Ton
```

## 📁 Struktur Project

```
prediksi-padi-madura/
│
├── app.py                      # Main application file
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── check_model.py             # Model checker utility
│
├── models/                     # Model implementations
│   ├── des_model.py           # DES model
│   ├── des_pso_model.py       # DES with PSO optimization
│   ├── svr_model.py           # SVR model
│   └── svr_pso_model.py       # SVR with PSO optimization
│
├── utils/                      # Utility functions
│   ├── evaluation.py          # Model evaluation metrics
│   └── preprocessing.py       # Data preprocessing
│
├── assets/                     # Static assets
│   ├── style.css              # Custom CSS styles
│   └── logo_madura.png        # Logo (optional)
│
├── uploads/                    # Uploaded files directory
│
└── *.pkl                      # Saved models
    ├── model_SVR_PSO_GLOBAL.pkl
    └── ...
```

## 🤖 Model Machine Learning

### SVR-PSO Model (Recommended)

**Support Vector Regression** dengan optimasi **Particle Swarm Optimization**

#### Parameter yang Dioptimasi:
- **C** (0.1 - 1000): Regularization parameter
- **epsilon** (0.0001 - 10): Epsilon-tube
- **gamma** (0.001, 0.01, 0.1, 1, 'scale', 'auto'): Kernel coefficient

#### Hyperparameter PSO:
- **n_particles** (default: 50): Jumlah partikel
- **n_iter** (default: 100): Jumlah iterasi
- **w** (default: 0.8): Inertia weight
- **c1** (default: 1.7): Cognitive parameter
- **c2** (default: 1.3): Social parameter

#### Fitur Input:
1. **Tahun** (tahun_num)
2. **Luas Tanam** (Ha)
3. **Luas Panen** (Ha)
4. **Produktivitas** (Ton/Ha)
5. **Luas Sawah** (Ha)

#### Target Output:
- **Produksi** (Ton)

### Algoritma PSO

Particle Swarm Optimization adalah algoritma metaheuristik yang terinspirasi dari perilaku sosial burung dan ikan:

1. **Inisialisasi**: Generate random particles (solutions)
2. **Evaluasi**: Hitung fitness setiap particle (MAPE)
3. **Update**: 
   - Personal best (pbest)
   - Global best (gbest)
4. **Movement**: Update velocity dan position
5. **Iterasi**: Repeat hingga konvergen atau max iteration

```python
velocity = w * velocity + c1 * rand() * (pbest - position) + c2 * rand() * (gbest - position)
position = position + velocity
```

## 📊 Dataset

### Format Data CSV

| Kolom | Tipe | Satuan | Deskripsi |
|-------|------|--------|-----------|
| kabupaten | String | - | Nama kabupaten |
| Kecamatan | String | - | Nama kecamatan |
| Tahun | Integer | - | Tahun panen |
| Luas_Tanam | Float | Ha | Luas lahan tanam |
| Luas_Panen | Float | Ha | Luas lahan panen |
| Produktivitas | Float | Ton/Ha | Produktivitas per hektar |
| luas_sawah | Float | Ha | Total luas sawah |
| Produksi | Float | Ton | Total produksi (target) |

### Contoh Data

```csv
kabupaten,Kecamatan,Tahun,Luas_Tanam,Luas_Panen,Produktivitas,luas_sawah,Produksi
Bangkalan,Arosbaya,2021,4015,3826,2.31,2131,8821.42
Bangkalan,Arosbaya,2022,2800,2675,1.82,2131,4870.55
Bangkalan,Arosbaya,2023,2893,2765,3.78,2131,10448.64
Bangkalan,Arosbaya,2024,3313,3169,3.91,2131,12377.48
```

### Sumber Data
Data historis panen padi dari 4 kabupaten di Madura (2021-2024)

## 📸 Screenshots

### Dashboard Utama
![Dashboard](docs/images/dashboard.png)

### Upload Data
![Upload](docs/images/upload.png)

### Training Model
![Training](docs/images/training.png)

### Hasil Prediksi
![Results](docs/images/results.png)

### Prediksi Manual
![Manual](docs/images/manual-prediction.png)

## 📈 Performa Model

### Rata-rata MAPE per Model

| Model | MAPE (%) | RMSE | Training Time |
|-------|----------|------|---------------|
| DES | ~15-20% | Medium | Fast |
| DES-PSO | ~12-18% | Medium | Medium |
| SVR | ~10-15% | Low | Fast |
| **SVR-PSO** | **~5-10%** | **Very Low** | Medium-Slow |

> **Note**: SVR-PSO memberikan akurasi terbaik dengan MAPE rata-rata di bawah 10%

## 🔧 Troubleshooting

### Error: "Module not found"
```bash
pip install -r requirements.txt
```

### Error: "Model tidak ditemukan"
- Pastikan Anda sudah melakukan training model terlebih dahulu
- File `.pkl` harus ada di folder root

### Error: "Hasil prediksi negatif"
- Pastikan model sudah dilatih dengan benar
- Periksa apakah kombinasi kabupaten-kecamatan ada dalam data training
- Gunakan nilai input dalam range data historis

### Error: "NoneType has no attribute 'transform'"
- Sudah diperbaiki di versi terbaru
- Update file `models/svr_pso_model.py`

## 🤝 Kontributor

**Nur Rohma Widiya Ningsih**
- 🎓 Mahasiswa Informatika
- 📧 Email: [email@example.com](mailto:email@example.com)
- 🔗 LinkedIn: [profile-link](#)

## 📄 Lisensi

Project ini dilisensikan di bawah [MIT License](LICENSE)

```
MIT License

Copyright (c) 2025 Nur Rohma Widiya Ningsih

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 🙏 Acknowledgments

- Dataset dari BPS (Badan Pusat Statistik) Madura
- Komunitas Python dan Streamlit
- Referensi paper tentang PSO dan SVR

## 📞 Kontak & Support

Jika Anda memiliki pertanyaan atau menemukan bug, silakan:

1. **Buat Issue** di GitHub: [Issues](https://github.com/username/prediksi-padi-madura/issues)
2. **Email**: [email@example.com](mailto:email@example.com)
3. **Diskusi**: [Discussions](https://github.com/username/prediksi-padi-madura/discussions)

---

<div align="center">
  
**⭐ Jika project ini bermanfaat, berikan star di GitHub! ⭐**

Dibuat dengan ❤️ menggunakan Python & Streamlit

© 2025 Nur Rohma Widiya Ningsih. All Rights Reserved.

</div>
