# Contributing to Prediksi Padi Madura

Terima kasih atas minat Anda untuk berkontribusi! 🎉

## Cara Berkontribusi

### 1. Fork Repository
```bash
# Fork repository di GitHub, lalu clone
git clone https://github.com/YOUR-USERNAME/prediksi-padi-madura.git
cd prediksi-padi-madura
```

### 2. Buat Branch Baru
```bash
git checkout -b feature/nama-fitur
# atau
git checkout -b fix/nama-bug
```

### 3. Lakukan Perubahan
- Tulis kode yang clean dan readable
- Ikuti style guide Python (PEP 8)
- Tambahkan komentar jika diperlukan
- Test perubahan Anda

### 4. Commit Perubahan
```bash
git add .
git commit -m "feat: menambahkan fitur X"
# atau
git commit -m "fix: memperbaiki bug Y"
```

#### Commit Message Convention
- `feat:` untuk fitur baru
- `fix:` untuk bug fix
- `docs:` untuk perubahan dokumentasi
- `style:` untuk formatting
- `refactor:` untuk refactoring kode
- `test:` untuk testing
- `chore:` untuk maintenance

### 5. Push ke GitHub
```bash
git push origin feature/nama-fitur
```

### 6. Buat Pull Request
- Buka repository Anda di GitHub
- Klik "New Pull Request"
- Berikan judul dan deskripsi yang jelas
- Submit!

## Code Style Guide

### Python Style
- Gunakan 4 spasi untuk indentasi
- Maximum line length: 88 karakter
- Gunakan docstring untuk fungsi
- Import di awal file

```python
def calculate_mape(y_true, y_pred):
    """
    Hitung Mean Absolute Percentage Error
    
    Parameters:
    -----------
    y_true : array-like
        Nilai aktual
    y_pred : array-like
        Nilai prediksi
        
    Returns:
    --------
    float
        MAPE dalam persen
    """
    # Implementation
    pass
```

### Streamlit Best Practices
- Gunakan `st.cache_data` untuk caching
- Simpan state di `st.session_state`
- Buat komponen reusable

## Testing

Sebelum submit PR, pastikan:
- [ ] Aplikasi bisa dijalankan tanpa error
- [ ] Semua fitur berfungsi dengan baik
- [ ] Tidak ada warning atau error di console
- [ ] Kode sudah di-format dengan baik

## Ide Kontribusi

Berikut beberapa ide untuk berkontribusi:

### Fitur Baru
- [ ] Visualisasi data yang lebih interaktif
- [ ] Export report dalam format PDF
- [ ] Dashboard analytics
- [ ] Model ensemble (kombinasi beberapa model)
- [ ] API endpoint untuk prediksi

### Improvement
- [ ] Optimasi performa training
- [ ] UI/UX enhancement
- [ ] Dokumentasi yang lebih lengkap
- [ ] Unit testing
- [ ] Error handling yang lebih baik

### Bug Fixes
- Laporkan bug di [Issues](https://github.com/username/prediksi-padi-madura/issues)
- Submit fix melalui Pull Request

## Questions?

Jika ada pertanyaan, silakan:
1. Buka [Discussions](https://github.com/username/prediksi-padi-madura/discussions)
2. Email ke: email@example.com

Terima kasih! 🙏
