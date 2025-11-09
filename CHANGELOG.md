# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-11-09

### Added
- ✨ Fitur prediksi manual dengan input custom
- 📤 Upload data CSV dengan format Indonesia
- 🔧 Multiple metode imputasi missing value (Mean, Median, Forward Fill, Backward Fill)
- ✂️ Multiple metode split data (Train-Test, Per Tahun, Per Wilayah)
- 🤖 4 Model prediksi:
  - DES (Double Exponential Smoothing)
  - DES-PSO (DES dengan optimasi PSO)
  - SVR (Support Vector Regression)
  - SVR-PSO (SVR dengan optimasi PSO)
- 📊 Visualisasi hasil prediksi vs aktual
- 🎯 Prediksi manual untuk 72 kecamatan di Madura
- 💾 Auto-save model dalam format .pkl
- 📥 Export hasil prediksi ke CSV
- 🎨 Custom CSS styling dengan gradient
- 📱 Responsive design
- 🔍 Debug tools untuk troubleshooting

### Changed
- ✅ Format angka Indonesia (12.340,16 bukan 12,340.16)
- 🚀 Optimasi performa training dengan caching
- 📋 UI/UX improvements

### Fixed
- 🐛 Error `'NoneType' object has no attribute 'transform'` pada SVR-PSO
- 🐛 IndentationError di menu Prediksi Manual
- 🐛 Hasil prediksi negatif karena missing inverse transform scaler_y
- 🔧 Format angka yang tidak konsisten di seluruh aplikasi

### Security
- 🔒 Input validation untuk mencegah injection
- 🛡️ Safe file upload dengan type checking

## [0.9.0] - 2025-11-08

### Added
- 🎨 Initial UI design
- 📊 Basic data visualization
- 🤖 DES dan SVR model implementation

### Changed
- 📝 Improved documentation

## [0.1.0] - 2025-11-01

### Added
- 🎉 Initial project setup
- 📁 Project structure
- 📦 Dependencies configuration

---

## Upcoming Features (Roadmap)

### Version 1.1.0 (Planned)
- [ ] Model ensemble (kombinasi beberapa model)
- [ ] Dashboard analytics dengan metrics lengkap
- [ ] Export report PDF
- [ ] Visualisasi interaktif dengan Plotly
- [ ] Comparison antar model
- [ ] Historical predictions tracking

### Version 1.2.0 (Planned)
- [ ] API endpoint untuk prediksi
- [ ] Database integration
- [ ] User authentication
- [ ] Multi-user support
- [ ] Cloud deployment guide

### Version 2.0.0 (Future)
- [ ] Deep Learning models (LSTM, GRU)
- [ ] Real-time prediction
- [ ] Mobile app
- [ ] Integration dengan IoT sensors
- [ ] Rekomendasi sistem untuk optimasi panen

---

**Note**: Format tanggal: YYYY-MM-DD
