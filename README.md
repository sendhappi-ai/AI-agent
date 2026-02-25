# Executive OS AI Agent (Self-Hosted)

Private, persistent executive assistant with modular agents for planning, execution, memory, and reflection.

## Features in Scaffold
- FastAPI backend (Python)
- React dashboard frontend
- PostgreSQL + Redis + local Chroma vector memory
- Permission modes: **Observe**, **Ask Permission** (default), **Autonomous**
- Google integration scaffolding (Gmail + Calendar)
- Plaid integration scaffolding (transactions, categorization, budget summary)
- Daily executive brief generator
- User feedback loop and preference learning foundations
- JWT auth + encrypted financial fields (Fernet)

## Project Structure

```txt
backend/
  app/
    agents/
    api/v1/
    core/
    db/
    integrations/
    models/
    schemas/
    services/
frontend/
  src/
docs/
  architecture.md
  api_endpoints.md
  database_schema.sql
.env.example
docker-compose.yml
```

## Quick Start (Local)
1. Copy env template:
   ```bash
   cp .env.example .env
   ```
2. Generate Fernet key:
   ```bash
   python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
   ```
   Paste into `ENCRYPTION_KEY` in `.env`.
3. Start stack:
   ```bash
   docker compose up --build
   ```
4. Open:
   - API docs: `http://localhost:8000/docs`
   - Dashboard: `http://localhost:5173`

## Google OAuth Setup
1. Go to Google Cloud Console → APIs & Services.
2. Enable Gmail API + Google Calendar API.
3. Configure OAuth consent screen.
4. Create OAuth credentials (Web app).
5. Set redirect URI to:
   - `http://localhost:8000/api/v1/oauth/google/callback` (dev)
   - your production callback for deployed URL.
6. Place `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET` in `.env`.

## Plaid Setup
1. Create Plaid account + app in dashboard.
2. Copy sandbox `PLAID_CLIENT_ID` and `PLAID_SECRET`.
3. Set `PLAID_ENV=sandbox` in development.
4. Add credentials to `.env`.

## Deployment Guide (AWS Lightsail or DigitalOcean)

### 1) Provision VM
- Ubuntu 22.04
- Minimum: 2 vCPU, 4GB RAM
- Open ports: `22`, `80`, `443`, optionally `5173` (if not reverse proxied)

### 2) Install dependencies
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y docker.io docker-compose-plugin git nginx certbot python3-certbot-nginx
sudo usermod -aG docker $USER
newgrp docker
```

### 3) Clone + configure
```bash
git clone <your-private-repo-url> executive-os
cd executive-os
cp .env.example .env
```
Set production secrets in `.env`.

### 4) Run containers
```bash
docker compose up -d --build
```

### 5) Configure Nginx reverse proxy
- Route `https://your-domain` → frontend `5173`
- Route `https://your-domain/api` → backend `8000`

Example block:
```nginx
server {
    server_name your-domain.com;

    location /api/ {
        proxy_pass http://127.0.0.1:8000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location / {
        proxy_pass http://127.0.0.1:5173/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 6) SSL
```bash
sudo certbot --nginx -d your-domain.com
```

### 7) Production hardening checklist
- Change DB credentials from defaults.
- Restrict firewall to required ports.
- Store secrets in provider secret manager.
- Enable Docker restart policy.
- Add scheduled backups for Postgres volume.
- Add monitoring/log shipping.

## How Learning Works
After each task, frontend should ask: **"Was this acceptable?"** and call `POST /api/v1/preferences/feedback`.
Memory Agent stores preferences/corrections into Chroma. Reflection Agent (weekly cron) summarizes accepted/rejected trends and suggests automation tuning.

## Next Build Steps
- Replace integration stubs with real OAuth/Plaid token exchange flows.
- Add Celery or APScheduler for recurring jobs (daily brief, weekly reflection).
- Add push notifications (email/SMS/mobile).
- Add row-level encryption strategy via KMS for sensitive fields.
