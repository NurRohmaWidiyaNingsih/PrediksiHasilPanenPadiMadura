# API Documentation (Future Development)

## Overview

API endpoint untuk prediksi hasil panen padi (planned for v1.2.0)

## Authentication

```http
POST /api/auth/login
Content-Type: application/json

{
  "username": "user@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "expires_in": 3600
}
```

## Endpoints

### 1. Get Model Info

```http
GET /api/models
Authorization: Bearer {token}
```

**Response:**
```json
{
  "models": [
    {
      "id": "svr_pso_global",
      "name": "SVR-PSO Global",
      "version": "1.0.0",
      "accuracy": {
        "mape": 8.5,
        "rmse": 1234.56
      },
      "trained_at": "2025-11-09T10:30:00Z"
    }
  ]
}
```

### 2. Predict

```http
POST /api/predict
Authorization: Bearer {token}
Content-Type: application/json

{
  "model_id": "svr_pso_global",
  "kabupaten": "Bangkalan",
  "kecamatan": "Arosbaya",
  "tahun": 2024,
  "luas_tanam": 3313,
  "luas_panen": 3169,
  "produktivitas": 3.91,
  "luas_sawah": 2131
}
```

**Response:**
```json
{
  "prediction": {
    "produksi": 12340.16,
    "produktivitas_hasil": 3.89,
    "confidence": 0.92
  },
  "metadata": {
    "model_used": "SVR-PSO Global",
    "timestamp": "2025-11-09T10:35:00Z",
    "processing_time_ms": 45
  }
}
```

### 3. Batch Predict

```http
POST /api/predict/batch
Authorization: Bearer {token}
Content-Type: application/json

{
  "model_id": "svr_pso_global",
  "predictions": [
    {
      "kabupaten": "Bangkalan",
      "kecamatan": "Arosbaya",
      ...
    },
    {
      "kabupaten": "Sumenep",
      "kecamatan": "Kota Sumenep",
      ...
    }
  ]
}
```

### 4. Upload Data

```http
POST /api/data/upload
Authorization: Bearer {token}
Content-Type: multipart/form-data

file: data.csv
```

### 5. Train Model

```http
POST /api/models/train
Authorization: Bearer {token}
Content-Type: application/json

{
  "model_type": "svr_pso",
  "parameters": {
    "n_particles": 50,
    "n_iter": 100,
    "w": 0.8,
    "c1": 1.7,
    "c2": 1.3
  },
  "split_method": "train_test",
  "test_size": 0.2
}
```

## Error Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 400 | Bad Request |
| 401 | Unauthorized |
| 404 | Not Found |
| 500 | Internal Server Error |

## Rate Limiting

- **Free Tier**: 100 requests/hour
- **Premium**: 1000 requests/hour

## Python SDK Example

```python
import requests

# Login
response = requests.post('https://api.prediksi-padi.com/api/auth/login', 
    json={'username': 'user@example.com', 'password': 'pass'})
token = response.json()['token']

# Predict
headers = {'Authorization': f'Bearer {token}'}
data = {
    'model_id': 'svr_pso_global',
    'kabupaten': 'Bangkalan',
    'kecamatan': 'Arosbaya',
    'tahun': 2024,
    'luas_tanam': 3313,
    'luas_panen': 3169,
    'produktivitas': 3.91,
    'luas_sawah': 2131
}

response = requests.post('https://api.prediksi-padi.com/api/predict',
    headers=headers, json=data)
result = response.json()
print(f"Prediksi: {result['prediction']['produksi']} Ton")
```

## Webhooks (Planned)

Subscribe to model training completion events:

```http
POST /api/webhooks/subscribe
Content-Type: application/json

{
  "url": "https://your-app.com/webhook",
  "events": ["model.trained", "prediction.completed"]
}
```

---

**Status**: 🚧 Under Development
**Target Release**: v1.2.0
