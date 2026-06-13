# Flask Okun Data Dashboard

This is a small Flask web app that generates a chart image from `okun_data.csv` and renders it in `templates/home.html`.

## Run locally

1. Create and activate a Python virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the app:
   ```bash
   python3 main.py
   ```
4. Open `http://127.0.0.1:5000/` in your browser.

## Deployment

This project includes a `Procfile` so it can deploy to Heroku, Render, or another Python web host.

- `Procfile`: `web: gunicorn main:app`
- `requirements.txt`: Python dependencies

## Notes

- `main.py` is the Flask entry point.
- `get.py` builds the chart as a base64 image.
- `okun_data.csv` contains the dataset.
- `templates/home.html` is the UI page.
