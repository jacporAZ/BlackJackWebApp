
# Blackjack Trainer (Flask)

A minimal teaching webapp that shows how to integrate **Python (Flask)** with **HTML/CSS/JS** to teach perfect basic strategy and practice **Hi‑Lo card counting**.

## Quickstart

```bash
# 1) Create & activate a virtualenv (recommended)
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# Mac/Linux
source .venv/bin/activate

# 2) Install deps
pip install -r requirements.txt

# 3) Run
python app.py
# or
flask run
```

Then open `http://127.0.0.1:5000/`

## What this shows

- A **Flask** backend that renders HTML templates (Jinja) and exposes a **JSON API** (`/api/decision`) used by the frontend to ask for strategy advice.
- A small **Python basic-strategy engine** (`recommend_action`) that returns Hit/Stand/Double/Split for standard multi-deck, S17, DAS rules (no surrender).
- A simple **Hi‑Lo counting trainer** in client-side JavaScript.
- Clean HTML/CSS with a minimal responsive layout.

## Next steps / extensions

- Add a full game loop and session state to deal real hands (Flask session or server-side store).
- Support different rule sets (H17, surrender) and surface them as UI toggles.
- Add a **true count** calculator for shoe games (running count / decks remaining).
- Track user progress with SQLite + SQLAlchemy and show a dashboard.
- Add unit tests for `recommend_action` edge cases.
- Consider **FastAPI** if you prefer typed endpoints and auto docs.
- Use **HTMX** or WebSockets for real-time game updates with less JS.
- Deploy to Render, Fly.io, or a VPS with gunicorn + nginx.
# BlackJackWebApp
