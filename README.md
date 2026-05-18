# Briefly – Takeaway Extraction SaaS

**Placeholder name & logo** – Service name: **Briefly** (placeholder). Logo: use a generic placeholder image or none for now.

## Overview
A lightweight Flask API (and optional static UI) that takes a YouTube video URL and returns a concise two‑bullet‑point takeaway plus an estimated profit‑to‑budget ratio.

## Features
- `GET /takeaway?url=<YouTubeURL>` – JSON response `{title, url, takeaway, estimated_ratio}`
- Optional static UI (`/`) where users can paste a URL and see the result instantly.
- Free tier: 5 look‑ups per day per IP.
- Pay‑as‑you‑go: $0.01 per extra lookup (Stripe test mode).
- Pro tier: $9.99/mo for unlimited look‑ups, API key, priority processing.

## Tech Stack (default)
- **Python 3.11**
- **Flask**
- **yt‑dlp** for caption download and extraction
- **Docker** for deployment (Fly.io, Railway, Render, etc.)
- **Stripe** (test keys) for payments

## Setup (local dev)
```bash
# clone (or copy) repo
cd takeaway_saas_repo
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```
The service will listen on `http://127.0.0.1:5000`.

## Deploy (Fly.io example)
```bash
fly launch            # creates app, sets up Dockerfile
fly deploy            # pushes container
fly open              # opens the live URL
```
Replace the placeholder domain with your own if desired.

## Stripe (test mode)
The code uses the following placeholder test keys (replace with your own when going live):
- **Publishable key:** `pk_test_51J...`
- **Secret key:** `sk_test_51J...`

## License
MIT – feel free to modify, commercialize, or open‑source.
