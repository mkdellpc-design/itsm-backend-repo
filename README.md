# IT Service & Device Management Portal — Backend API

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Flexible_Server-336791?logo=postgresql&logoColor=white)
![Azure](https://img.shields.io/badge/Microsoft_Azure-Private_VM-0078D4?logo=microsoftazure&logoColor=white)

This repository contains the **Python FastAPI** backend service and `systemd` unit configuration for the 3-tier IT Service & Device Management Portal.

## ⚙️ Endpoints
- `GET /api/health` — Live API & PostgreSQL database connectivity check
- `GET /api/devices` — List all registered IT devices
- `POST /api/devices` — Register a new device
- `DELETE /api/devices/{device_id}` — Remove a device by ID

## 🚀 Local Setup
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
