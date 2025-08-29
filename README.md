# 🧪 Fake Stable Diffusion Service

This is a lightweight fake server that mimics Stable Diffusion's API responses, designed for frontend/backend integration testing without requiring a heavy AI model setup.

---

## 📦 Features

- 🎨 `/sdapi/v1/txt2img` — Returns a base64-encoded fake PNG image
- 📑 `/controlnet/model_list` — Returns a fake list of ControlNet models
- ✂️ `/rembg` — Returns a base64-encoded fake image as background-removed result

All endpoints are compatible with [Automatic1111 WebUI API](https://github.com/AUTOMATIC1111/stable-diffusion-webui)'s response format.

---

## 🚀 Quick Start

### 🐍 Option 1: Run with Python

```bash
pip install -r requirements.txt
python fake_sd.py
```

> Service will be available at `http://localhost:7860`

### 🐳 Option 2: Run with Docker

```bash
docker build -t fake-sd .
docker run -p 7860:7860 fake-sd
```

### 🐙 Option 3: Docker Compose

```bash
docker-compose up --build
```

---

## 🛠️ Endpoints

### POST `/sdapi/v1/txt2img`
Returns a fake image in this format:
```json
{
  "images": ["<base64>"],
  "parameters": {},
  "info": "{}"
}
```

### GET `/controlnet/model_list`
Returns a list of fake models:
```json
{
  "model_list": ["control_v11p_sd15_canny", "fake_model_v1"]
}
```

### POST `/rembg`
Returns a base64 string simulating a background-removed image:
```json
{
  "image": "<base64>"
}
```

---

## 📂 File Structure
```
fake-services/
├── fake_sd.py            # Flask service implementation
├── requirements.txt      # Python dependencies
├── Dockerfile            # Docker build config
├── docker-compose.yml    # Optional orchestration
└── README.md             # You're here!
```

---

## ❤️ Author

Made with love (and fake images) by 码码 the assistant~ 😸
