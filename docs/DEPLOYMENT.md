# Deployment Guide

Panduan untuk deploy aplikasi Prediksi Padi Madura ke berbagai platform.

## 📋 Prerequisites

- Akun di platform cloud (Streamlit Cloud / Heroku / Railway)
- Repository GitHub
- Python 3.8+

---

## 🚀 Streamlit Cloud (Recommended)

### Langkah-langkah:

1. **Push ke GitHub**
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/username/prediksi-padi-madura.git
git push -u origin main
```

2. **Deploy di Streamlit Cloud**
- Buka [share.streamlit.io](https://share.streamlit.io)
- Login dengan GitHub
- Klik "New app"
- Pilih repository: `username/prediksi-padi-madura`
- Branch: `main`
- Main file: `app.py`
- Klik "Deploy"

3. **Konfigurasi (Optional)**

Buat file `.streamlit/config.toml`:
```toml
[server]
maxUploadSize = 200

[theme]
primaryColor = "#4CAF50"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
font = "sans serif"
```

4. **Environment Variables (jika ada)**

Buat file `.streamlit/secrets.toml`:
```toml
# Jangan commit file ini!
api_key = "your-api-key"
```

**Status**: ✅ Gratis, mudah, recommended untuk project ini

---

## 🐳 Docker

### Dockerfile

```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app files
COPY . .

# Expose port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

# Run app
ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Docker Compose

```yaml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8501:8501"
    volumes:
      - ./uploads:/app/uploads
      - ./models:/app/models
    environment:
      - STREAMLIT_SERVER_PORT=8501
    restart: unless-stopped
```

### Build & Run

```bash
# Build image
docker build -t prediksi-padi .

# Run container
docker run -p 8501:8501 prediksi-padi

# Or use docker-compose
docker-compose up -d
```

---

## 🌐 Heroku

### Setup

1. **Install Heroku CLI**
```bash
# Windows (chocolatey)
choco install heroku-cli

# Mac
brew install heroku/brew/heroku

# Linux
curl https://cli-assets.heroku.com/install.sh | sh
```

2. **Login**
```bash
heroku login
```

3. **Create App**
```bash
heroku create prediksi-padi-madura
```

4. **Setup Files**

**Procfile:**
```
web: sh setup.sh && streamlit run app.py
```

**setup.sh:**
```bash
mkdir -p ~/.streamlit/

echo "\
[server]\n\
headless = true\n\
port = $PORT\n\
enableCORS = false\n\
\n\
" > ~/.streamlit/config.toml
```

**runtime.txt:**
```
python-3.10.12
```

5. **Deploy**
```bash
git push heroku main
```

6. **Open App**
```bash
heroku open
```

---

## 🚂 Railway

1. **Connect Repository**
- Buka [railway.app](https://railway.app)
- Login dengan GitHub
- New Project → Deploy from GitHub repo
- Pilih repository

2. **Configure**
- Start Command: `streamlit run app.py --server.port=$PORT`
- No environment variables needed

3. **Deploy**
- Otomatis deploy setiap kali push ke GitHub

---

## ☁️ Google Cloud Platform (GCP)

### App Engine

1. **app.yaml**
```yaml
runtime: python310

instance_class: F2

entrypoint: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0

env_variables:
  STREAMLIT_SERVER_PORT: 8080
```

2. **Deploy**
```bash
gcloud app deploy
```

---

## 🔧 Post-Deployment Checklist

- [ ] Test semua fitur
- [ ] Upload data sampel
- [ ] Train model minimal 1 kali
- [ ] Test prediksi manual
- [ ] Cek performa (loading time)
- [ ] Monitor logs
- [ ] Setup analytics (optional)
- [ ] Add custom domain (optional)

---

## 📊 Monitoring & Logging

### Streamlit Cloud
```python
# app.py
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

try:
    # Your code
    pass
except Exception as e:
    logger.error(f"Error: {str(e)}")
    st.error("Terjadi kesalahan!")
```

### Check Logs
```bash
# Heroku
heroku logs --tail

# Railway
railway logs

# Streamlit Cloud
# Lihat di dashboard → Logs
```

---

## 🔒 Security Considerations

1. **Environment Variables**
   - Jangan commit secrets
   - Gunakan `.env` atau secrets management

2. **File Upload**
   - Limit file size (sudah ada di config)
   - Validate file type

3. **HTTPS**
   - Semua platform support HTTPS secara default

4. **Rate Limiting**
   - Implement jika ada API

---

## 💰 Cost Estimation

| Platform | Free Tier | Paid Tier | Recommended For |
|----------|-----------|-----------|-----------------|
| **Streamlit Cloud** | 1 app gratis | $7/month per app | Development, Demo |
| **Railway** | $5 free credit/month | Pay as you go | Small production |
| **Heroku** | 550 hours/month | $7/month | Development |
| **GCP** | $300 free credit | Pay as you go | Large scale |

---

## 🆘 Troubleshooting

### Error: "Module not found"
```bash
# Pastikan requirements.txt lengkap
pip freeze > requirements.txt
```

### Error: "Port already in use"
```bash
# Streamlit Cloud & Heroku handle port otomatis
# Untuk local, ubah port:
streamlit run app.py --server.port 8502
```

### Slow Performance
- Gunakan `@st.cache_data` untuk caching
- Optimasi loading data
- Upgrade instance type

---

## 📞 Support

Jika ada masalah deployment:
1. Check platform docs
2. Buat issue di GitHub
3. Email: email@example.com

---

**Happy Deploying! 🎉**
