# My Flask Web Application

This project is organized into separate frontend and backend folders.

## Folder structure

- `frontend/templates/` — HTML pages
- `frontend/static/` — CSS, JavaScript, and images
- `backend/app.py` — Flask backend and routes
- `backend/database/` — SQLite database
- `requirements.txt` — Python dependencies
- `Procfile` — Render/Gunicorn start command

## Run on Windows (VS Code PowerShell)

1. Install Python 3.
2. Open this `MyFlaskProject` folder in VS Code.
3. Open Terminal > New Terminal.
4. Install dependencies:

   ```powershell
   py -m pip install -r requirements.txt
   ```

5. Start the Flask server:

   ```powershell
   py -m backend.app
   ```

6. Open `http://127.0.0.1:5000` in your browser.
7. Stop with Ctrl+C.

## Deploy on Render

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn backend.app:app`

Set a strong `SECRET_KEY` environment variable in the hosting dashboard.
The SQLite database is stored in `backend/database/database.db`. For persistent
production data, configure a persistent disk or use a managed database.
