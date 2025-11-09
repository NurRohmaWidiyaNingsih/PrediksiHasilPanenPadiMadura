# User Guide - Prediksi Padi Madura

Panduan lengkap penggunaan aplikasi untuk pengguna.

## 📑 Daftar Isi
1. [Persiapan Data](#persiapan-data)
2. [Upload Data](#upload-data)
3. [Preprocessing](#preprocessing)
4. [Training Model](#training-model)
5. [Melihat Hasil](#melihat-hasil)
6. [Prediksi Manual](#prediksi-manual)
7. [Tips & Tricks](#tips--tricks)
8. [FAQ](#faq)

---

## 📊 Persiapan Data

### Format File CSV

Pastikan file CSV Anda memiliki kolom berikut:

| Kolom | Wajib | Format | Contoh |
|-------|-------|--------|--------|
| kabupaten | Ya | Text | Bangkalan |
| Kecamatan | Ya | Text | Arosbaya |
| Tahun | Ya | Integer | 2024 |
| Luas_Tanam | Ya | Decimal | 3313.00 |
| Luas_Panen | Ya | Decimal | 3169.00 |
| Produktivitas | Ya | Decimal | 3.91 |
| luas_sawah | Ya | Decimal | 2131.00 |
| Produksi | Ya | Decimal | 12377.48 |

### Contoh Data CSV

```csv
kabupaten,Kecamatan,Tahun,Luas_Tanam,Luas_Panen,Produktivitas,luas_sawah,Produksi
Bangkalan,Arosbaya,2021,4015,3826,2.31,2131,8821.42
Bangkalan,Arosbaya,2022,2800,2675,1.82,2131,4870.55
Bangkalan,Arosbaya,2023,2893,2765,3.78,2131,10448.64
Bangkalan,Arosbaya,2024,3313,3169,3.91,2131,12377.48
```

### Format Angka

Aplikasi mendukung 2 format:
- **Format Indonesia**: `12.340,16` (titik = ribuan, koma = desimal)
- **Format Internasional**: `12340.16` (titik = desimal)

> **Note**: Format akan otomatis terdeteksi dan dikonversi

---

## 📤 Upload Data

### Langkah-langkah:

1. **Klik menu "📤 Upload Data"** di sidebar
2. **Klik tombol "📂 Upload 1 File Data (CSV)"**
3. **Pilih file CSV** dari komputer Anda
4. **Tunggu proses upload**
5. **Periksa cuplikan data** yang ditampilkan

### Validasi Data

Aplikasi akan menampilkan:
- ✅ Jumlah baris dan kolom
- ✅ Nama kolom
- ✅ Tipe data setiap kolom
- ✅ Cuplikan 10 baris pertama

### Troubleshooting Upload

| Masalah | Solusi |
|---------|--------|
| File tidak bisa di-upload | Pastikan format CSV dan ukuran < 200MB |
| Kolom tidak terdeteksi | Cek nama kolom sesuai format yang diminta |
| Angka tidak terbaca | Pastikan tidak ada karakter aneh di data |

---

## 🔧 Preprocessing

### 1. Imputasi Missing Value

**Kapan digunakan?**
- Jika ada data yang hilang/kosong
- Ditandai dengan nilai NaN atau NULL

**Metode yang tersedia:**

#### a. Mean (Rata-rata)
```
Nilai kosong = rata-rata dari nilai yang ada
Cocok untuk: Data numerik yang distribusinya normal
```

#### b. Median (Nilai Tengah)
```
Nilai kosong = nilai tengah dari data yang diurutkan
Cocok untuk: Data dengan outlier
```

#### c. Forward Fill
```
Nilai kosong = nilai sebelumnya
Cocok untuk: Data time series
```

#### d. Backward Fill
```
Nilai kosong = nilai sesudahnya
Cocok untuk: Data time series
```

**Cara menggunakan:**
1. Pilih metode imputasi
2. Klik "Terapkan Imputasi"
3. Lihat perbandingan sebelum/sesudah
4. Data siap untuk step berikutnya

---

### 2. Split Data

**Tujuan:** Membagi data menjadi training dan testing

#### Metode A: Train-Test Split (Random)

**Proporsi:**
- 80:20 → 80% training, 20% testing
- 70:30 → 70% training, 30% testing
- 60:40 → 60% training, 40% testing

**Contoh:**
```
Total data: 100 baris
Split 80:20 → Training: 80 baris, Testing: 20 baris
```

#### Metode B: Per Tahun

**Cara kerja:**
```
Pilih tahun untuk testing (misal: 2024)
→ Training: 2021, 2022, 2023
→ Testing: 2024
```

**Cocok untuk:** Prediksi tahun depan

#### Metode C: Per Wilayah

**Cara kerja:**
```
Pilih wilayah untuk testing (misal: Sumenep)
→ Training: Bangkalan, Sampang, Pamekasan
→ Testing: Sumenep
```

**Cocok untuk:** Prediksi wilayah baru

### Normalisasi Data

**Apa itu?**
Mengubah skala data ke range 0-1 atau standardisasi

**Kapan digunakan?**
- ✅ Untuk model SVR (sangat direkomendasikan)
- ❌ Untuk model DES (tidak perlu)

**Cara:**
- Centang "✅ Normalisasi Data (StandardScaler)"
- Otomatis diterapkan saat split

---

## 🤖 Training Model

### Model yang Tersedia

#### 1. DES (Double Exponential Smoothing)
- **Tipe**: Time Series
- **Kecepatan**: ⚡ Cepat (1-2 menit)
- **Akurasi**: ⭐⭐⭐ (MAPE ~15-20%)
- **Cocok untuk**: Data dengan trend linear

#### 2. DES-PSO
- **Tipe**: Time Series + Optimization
- **Kecepatan**: ⚡⚡ Sedang (3-5 menit)
- **Akurasi**: ⭐⭐⭐⭐ (MAPE ~12-18%)
- **Cocok untuk**: Data time series kompleks

#### 3. SVR
- **Tipe**: Machine Learning
- **Kecepatan**: ⚡⚡ Sedang (2-3 menit)
- **Akurasi**: ⭐⭐⭐⭐ (MAPE ~10-15%)
- **Cocok untuk**: Data dengan banyak fitur

#### 4. SVR-PSO ⭐ (RECOMMENDED)
- **Tipe**: Machine Learning + Optimization
- **Kecepatan**: ⚡⚡⚡ Lambat (10-30 menit)
- **Akurasi**: ⭐⭐⭐⭐⭐ (MAPE ~5-10%)
- **Cocok untuk**: Akurasi maksimal

### Hyperparameter PSO

**Untuk pengguna lanjutan:**

| Parameter | Default | Range | Fungsi |
|-----------|---------|-------|--------|
| n_particles | 50 | 10-200 | Jumlah solusi yang dicari |
| n_iter | 100 | 50-300 | Jumlah iterasi optimasi |
| w | 0.8 | 0.4-0.9 | Inertia (momentum) |
| c1 | 1.7 | 1.0-2.0 | Cognitive (individual) |
| c2 | 1.3 | 1.0-2.0 | Social (global) |

**Tips:**
- ⬆️ **n_particles** → Lebih banyak eksplorasi, lebih lambat
- ⬆️ **n_iter** → Lebih optimal, lebih lambat
- Gunakan default untuk hasil terbaik

### Proses Training

1. **Pilih model** dari dropdown
2. **Atur hyperparameter** (optional)
3. **Klik "🚀 Train Model"**
4. **Tunggu proses training**
   - Progress bar akan muncul
   - Log training ditampilkan
   - Waktu estimasi: 10-30 menit (SVR-PSO)
5. **Model otomatis tersimpan** (.pkl)

---

## 📊 Melihat Hasil

### Metrik Evaluasi

#### MAPE (Mean Absolute Percentage Error)
```
MAPE = rata-rata(|Aktual - Prediksi| / Aktual) × 100%

Interpretasi:
< 10%  → Sangat Baik ⭐⭐⭐⭐⭐
10-20% → Baik ⭐⭐⭐⭐
20-50% → Cukup ⭐⭐⭐
> 50%  → Kurang Baik ⭐⭐
```

#### RMSE (Root Mean Squared Error)
```
RMSE = √(rata-rata((Aktual - Prediksi)²))

Interpretasi:
Semakin kecil semakin baik
Dalam satuan yang sama dengan target (Ton)
```

### Visualisasi

**Grafik Prediksi vs Aktual:**
- Garis biru = Nilai aktual
- Garis merah = Nilai prediksi
- Semakin dekat semakin baik

**Tabel Detail:**
- Per kecamatan
- Per tahun
- MAPE dan RMSE per region

### Download Hasil

Klik "📥 Download Hasil Prediksi (CSV)" untuk:
- Menyimpan hasil
- Analisis lebih lanjut
- Dokumentasi

---

## 🎯 Prediksi Manual

### Kapan Digunakan?

- ✅ Prediksi skenario "what-if"
- ✅ Prediksi tahun depan
- ✅ Prediksi dengan input custom

### Cara Menggunakan:

#### Step 1: Pilih Lokasi
```
Kabupaten: Bangkalan
Kecamatan: Arosbaya
```

#### Step 2: Input Nilai Fitur
```
Tahun: 2025
Luas Tanam: 3.500 Ha
Luas Panen: 3.300 Ha
Produktivitas: 4,00 Ton/Ha
Luas Sawah: 2.131 Ha
```

#### Step 3: Prediksi
```
Klik: 🚀 Prediksi Hasil Panen
→ Hasil: 13.200,00 Ton
```

### Interpretasi Hasil

**Hasil Normal:**
```
Produksi: 12.340,16 Ton
Produktivitas Hasil: 3,89 Ton/Ha
Status: ✅ Sesuai ekspektasi
```

**Hasil Warning:**
```
⚠️ Hasil prediksi negatif (-60 Ton)
Kemungkinan:
- Model belum dilatih untuk region ini
- Input di luar range data training
- Perlu retrain model
```

### Tips Input Data

1. **Gunakan nilai realistis**
   - Lihat contoh di "💡 Contoh Nilai Input"
   - Sesuaikan dengan data historis

2. **Cek informasi model**
   - Buka "ℹ️ Informasi Model"
   - Pastikan region tersedia

3. **Debug jika error**
   - Buka "🔍 Debug Info"
   - Cek data yang dikirim ke model

---

## 💡 Tips & Tricks

### Meningkatkan Akurasi

1. **Data Berkualitas**
   - Lengkapi missing values
   - Hapus outlier ekstrim
   - Tambah data tahun terbaru

2. **Pilih Model yang Tepat**
   - SVR-PSO untuk akurasi maksimal
   - DES untuk kecepatan

3. **Tuning Hyperparameter**
   - Coba berbagai kombinasi
   - Catat hasil terbaik

### Efisiensi Waktu

1. **Start Small**
   - Test dengan data kecil dulu
   - Baru train full dataset

2. **Cache Model**
   - Model tersimpan otomatis
   - Tidak perlu train ulang

3. **Parallel Processing**
   - Tutup aplikasi lain saat training
   - Gunakan komputer dengan RAM cukup

---

## ❓ FAQ

### Q: Berapa lama waktu training?
**A:** 
- DES: 1-2 menit
- SVR-PSO: 10-30 menit (tergantung data)

### Q: Apakah bisa prediksi untuk kecamatan baru?
**A:** Tidak. Model hanya bisa prediksi untuk kecamatan yang ada dalam data training.

### Q: Hasil prediksi negatif, kenapa?
**A:** 
1. Model belum dilatih untuk region tersebut
2. Input di luar range training data
3. Perlu retrain model dengan data lebih lengkap

### Q: Bisa export hasil ke Excel?
**A:** Ya, download CSV lalu buka di Excel.

### Q: Model mana yang paling akurat?
**A:** SVR-PSO memberikan akurasi terbaik (MAPE ~5-10%).

### Q: Apakah perlu normalisasi data?
**A:** 
- SVR: **Sangat direkomendasikan** ✅
- DES: **Tidak perlu** ❌

### Q: Bagaimana cara retrain model?
**A:** Ulangi dari step Upload Data → Training Model

### Q: Apakah data aman?
**A:** Ya, data hanya tersimpan lokal di session Streamlit.

---

## 📞 Bantuan

Jika masih ada pertanyaan:
1. Baca dokumentasi lengkap di [README.md](../README.md)
2. Cek [Troubleshooting](#troubleshooting-upload)
3. Buat issue di GitHub
4. Email: email@example.com

---

**Selamat menggunakan! 🎉**
