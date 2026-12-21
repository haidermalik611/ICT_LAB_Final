# Campus Computer Lab Help Desk (CS-117 Open-Ended Lab)

A simple, working help desk solution built for the CS-117 Introduction to ICT Open-Ended Lab using fictional data only.

## Features
- **Task 1 (Help Desk Web Page):** Static HTML/CSS/SVG page (`index.html`, `style.css`, `helpdesk-icon.svg`) explaining how students report lab issues, plus an intentional `404` test link for DevTools verification.
- **Task 2 (Device Inventory & SQLite):** Cleaned device records (`devices_clean.csv` from `devices_raw.csv`) imported into `helpdesk.db`, with 3 practical lab-staff SQL queries in `queries.sql`.
- **Task 3 (Backup Estimator):** Python 3 script (`backup_estimator.py`) that sums file sizes with input validation, converts GB to MB (`1 GB = 1024 MB`), estimates transfer time (`(total MB * 8) / speed`), supports multiple backup copies, and warns when free space falls below 20%.
- **Task 4 (Git & GitHub):** Version-controlled with meaningful commits, `.gitignore`, and a feature branch (`feature/backup-copies`) merged via Pull Request.
- **Task 5 (Cloud & VM Plan):** Practical local/VM/cloud architecture, service models (SaaS/IaaS), view-only share & revoke test, and risk matrix documented in `report.md`.

## Files in This Repository
- `index.html`, `style.css`, `helpdesk-icon.svg` — Help desk web page and assets
- `devices_raw.csv`, `devices_clean.csv` — Starter and cleaned fictional device data
- `helpdesk.db` — SQLite database containing the `devices` table
- `queries.sql` — 3 SQL queries for lab staff
- `backup_estimator.py` — Python 3 backup size and time estimator
- `report.md` — Full lab report (design, screenshots, cleaning/SQL, tests, cloud/VM plan, reflection)
- `screenshots/` — Folder for `200_ok.png` and `404_not_found.png` DevTools screenshots
- `.gitignore` — Excludes cache and OS temp files

## How to Run
1. **Start the Web Page (Task 1):**
   ```bash
   python -m http.server 8000
   ```
   Open `http://localhost:8000` in your browser. Press `Ctrl + C` in the terminal to stop the server.
2. **Inspect the Database (Task 2):**
   Open `helpdesk.db` in **DB Browser for SQLite** and run the queries in `queries.sql`.
3. **Run the Backup Estimator (Task 3):**
   ```bash
   python backup_estimator.py
   ```
   (Requires Python 3.8+, standard library only — no `pip install` needed.)

## Privacy Notice
All device IDs, names, and contacts in this project are fictional demo data. No real passwords or personal records are included.
