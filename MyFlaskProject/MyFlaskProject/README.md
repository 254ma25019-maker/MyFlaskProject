# My Flask Web Application

A beginner-friendly full-stack website: Python Flask backend + HTML/CSS/JavaScript frontend + SQLite.

## Run on Windows (VS Code PowerShell)

1. Install Python 3 from https://www.python.org (tick **"Add Python to PATH"**).
2. Open the `MyFlaskProject` folder in VS Code (**File > Open Folder**).
3. Open the terminal: **Terminal > New Terminal** (PowerShell).
4. Install Flask:
   ```
   py -m pip install flask
   ```
   (or `py -m pip install -r requirements.txt`)
5. Run the app:
   ```
   py app.py
   ```
6. Open your browser at **http://127.0.0.1:5000**
7. Stop the server with **Ctrl + C**.

## Pages
- `/` Home  - `/about` About  - `/contact` Contact form (saves messages to `database/database.db`)

The database file and table are created automatically on first run.

## View saved messages (optional)
```
py -c "import sqlite3;print(sqlite3.connect('database/database.db').execute('select * from contacts').fetchall())"
```
