# Cloud Complaint Management System

A responsive Flask application for submitting complaints, viewing their progress, and managing complaint statuses.

## Included screens

- Home page with service overview and live complaint summaries
- Complaint submission form
- Complaint tracking dashboard with search and status filters
- Admin dashboard with summary cards and status controls

## Run locally (Windows PowerShell)

Open PowerShell in this folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Notes

- Data is stored in a local SQLite database created automatically in Flask's `instance` folder.
- This package is a local academic/demo build. The `/admin` page is not protected by authentication yet. Add proper admin login, CSRF protection, secure secrets, and production server settings before deploying it publicly.
- The secret key in `app.py` is a development placeholder and must be replaced before deployment.
