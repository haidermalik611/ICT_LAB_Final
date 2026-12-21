# CS-117 Open-Ended Lab Report: Campus Computer Lab Help Desk

**Student Name:** Haider Ali Malik  
**CMS ID:** 592604  
**Class:** 2K26-CS16 (BSCS SEECS, Section C)  
**Course:** CS-117 Introduction to ICT  

---

## 1. Design and Why I Chose It

I kept the Campus Computer Lab Help Desk simple, modular, and dependency-free so every part runs reliably offline on standard lab computers and is easy to maintain:
- **Web Front-End (`index.html`, `style.css`, `helpdesk-icon.svg`):** A single static HTML page with an external stylesheet and lightweight SVG icon gives students clear step-by-step reporting instructions without needing a complex web framework.
- **Device Inventory (`devices_clean.csv` → `helpdesk.db` + `queries.sql`):** Cleaning the spreadsheet into a normalized CSV and importing it into SQLite makes searching, grouping, and counting devices faster and less error-prone than editing raw spreadsheets.
- **Backup Estimator (`backup_estimator.py`):** A standard-library Python CLI script validates every numeric input with `while` loops, sums file sizes with a `for` loop, checks capacity with `if/else`, and includes a practical redundancy feature (multiple backup copies plus a `< 20%` low-space warning).

---

## 2. Browser Evidence: 200 and 404 Requests

Served locally using `python -m http.server 8000` and inspected in Browser DevTools → **Network** tab at `http://localhost:8000`:

| Request URL | Status | Meaning |
| :--- | :---: | :--- |
| `GET /` (`index.html`) | **200 OK** | Server found and returned the help desk web page |
| `GET /style.css` | **200 OK** | Server found and returned the linked stylesheet |
| `GET /helpdesk-icon.svg` | **200 OK** | Server found and returned the header icon |
| `GET /missing-resource.html` | **404 Not Found** | Intentional missing link — server answered, but no file exists at that path |

**Why a 404 does not mean the server is down:**  
If the HTTP server were stopped or unreachable, the browser would fail to connect at all and show a connection error (no HTTP status code). Receiving `404 Not Found` proves the Python server **is running**, received the browser's request, checked the folder, and sent back a valid HTTP response explaining that the specific requested file does not exist.

### Screenshots
*(Save your two DevTools Network tab screenshots inside the `screenshots/` folder with these filenames so GitHub renders them automatically:)*

![200 OK Network Request](screenshots/200_ok.png)

![404 Not Found Network Request](screenshots/404_not_found.png)

---

## 3. Data Cleaning Decisions and SQL Query Results

### Data Cleaning Decisions (`devices_raw.csv` → `devices_clean.csv`)
1. **Removed extra spaces:** Trimmed leading and trailing spaces in every field (fixed `" desktop "` on `D202`).
2. **Standardized capitalization:** Converted `device_id` to uppercase and `device_type`, `status`, and `assigned_to` to Title Case (`desktop` → `Desktop`, `active` → `Active`, `printer` → `Printer`, `LAPTOP` → `Laptop`) so SQL grouping treats identical types as one group.
3. **Resolved duplicate `D203` and missing `status`:** Row 3 (`D203,Printer,Repair,Lab A`) and Row 4 (`D203,printer,,Lab A`) both describe the printer in `Lab A`, with Row 4 missing its status. I kept the complete record (`D203,Printer,Repair,Lab A`) and removed the incomplete duplicate so `device_id` can safely serve as a unique `PRIMARY KEY` in SQLite (6 clean rows total). *(If Lab A physically had two separate printers, staff would assign a new ID like `D207` and verify its status.)*

### SQL Query Results (`helpdesk.db`, table `devices`)

**Query 1 — Which devices currently need repair, and where/who are they assigned to?**
| device_id | device_type | assigned_to |
| :--- | :--- | :--- |
| D203 | Printer | Lab A |
| D206 | Desktop | Bilal |

**Query 2 — How many devices does the lab have of each device type?**
| device_type | device_count |
| :--- | :---: |
| Desktop | 2 |
| Laptop | 2 |
| Printer | 1 |
| Router | 1 |

**Query 3 — How many devices are in each status (`Active`, `Repair`, `Spare`)?**
| status | status_count |
| :--- | :---: |
| Active | 3 |
| Repair | 2 |
| Spare | 1 |

---

## 4. Program Test Cases (`backup_estimator.py`)

Formulas used: `1 GB = 1024 MB` and `time (seconds) = (total MB × 8) / speed (Mbps)`.  
Own feature (developed on branch `feature/backup-copies`): asks for number of backup copies and displays a **Low-Space Warning** when less than 20% storage remains free.

| Test Case | Inputs | Predicted Result | Actual Result | Pass? |
| :--- | :--- | :--- | :--- | :---: |
| **1. Normal Case (1 copy)** | 3 files (`200`, `350`, `474` MB), `4` GB storage, `100` Mbps, `1` copy | Total = `1024.00 MB` (`1.00 GB`); Avail = `4096.00 MB`; **FITS** (`3072.00 MB` / `75.0%` free); Time = `81.92 s` (`1 min 21.92 sec`) | Matched exactly (`1024.00 MB`, `81.92 seconds (1 min 21.92 sec)`, `FITS! Remaining space: 3072.00 MB (3.00 GB, 75.0% free)`) | PASS |
| **2. Own Feature (2 copies + Low-Space Warning)** | 3 files (`200`, `350`, `474` MB), `2.4` GB storage, `100` Mbps, `2` copies | Total = `2048.00 MB` (`2.00 GB`); Avail = `2457.60 MB`; **FITS** (`409.60 MB` / `16.7%` free) + **Low-Space Warning**; Time = `163.84 s` | Matched exactly (`2048.00 MB`, `163.84 seconds (2 min 43.84 sec)`, `16.7% free`, printed `WARNING: Low space remaining after backup`) | PASS |
| **3. Does Not Fit** | 2 files (`3000`, `2500` MB), `4` GB storage, `50` Mbps, `1` copy | Total = `5500.00 MB` (`5.37 GB`); Avail = `4096.00 MB`; **DOES NOT FIT** (short by `1404.00 MB` / `1.37 GB`); Time = `880.00 s` | Matched exactly (`DOES NOT FIT. Short by 1404.00 MB (1.37 GB).`, `880.00 seconds (14 min 40.00 sec)`) | PASS |
| **4. Invalid / Zero / Negative Inputs** | Count: `0`, `-2`, `abc` → `1`; Size: `-50` → `512` MB; Storage: `0` → `2` GB; Speed: `-10` → `64` Mbps; Copies: `0` → `1` | Rejects every invalid/zero/negative entry with clear prompts; computes `512.00 MB`, `64.00 s`, **FITS** (`1536.00 MB` / `75.0%` free) | Rejected every invalid input cleanly without crashing; final output matched exactly (`64.00 seconds`, `1536.00 MB` remaining) | PASS |

---

## 5. Cloud and Virtual Machine Plan

| Lab Need | Recommended Location | Service Model | Justification |
| :--- | :--- | :--- | :--- |
| Daily lab work & primary `helpdesk.db` database | **Local Lab PC** | On-premises (Local) | Works offline without internet dependence and keeps direct control over master records |
| Off-site backup copy of `devices_clean.csv`, `queries.sql`, and docs | **University-Approved Cloud Storage** (Google Drive / OneDrive) | **SaaS** | Ready-to-use browser service with built-in version history and folder permissions; zero server setup |
| Code tracking, branching, and peer review | **GitHub** | **SaaS** | Provides version history, feature branches, and Pull Request comments |
| Safe sandbox to test Linux tools and commands | **Local Virtual Machine** (Ubuntu on VirtualBox) | Local Virtualization *(or **IaaS** cloud VM if laptops lack RAM/CPU)* | Isolates Linux experiments from the host OS with zero cloud hosting fees |

### Controlled Sharing & Revocation Test
Uploaded a fictional copy of `devices_clean.csv` to approved cloud storage, shared it with one classmate using **Viewer (View-only)** access (with public "Anyone with the link" turned OFF), confirmed they could view but not edit, and then **revoked their access** so the share link immediately denied access.

### Risk and Mitigation Table

| Risk | How to Reduce It |
| :--- | :--- |
| **Accidental oversharing** (public link exposes records) | Keep public link sharing OFF, apply least privilege (View-only first), and revoke temporary shares right after verification |
| **Account compromise** (unauthorized login or edits) | Use a strong unique password, enable two-factor authentication (2FA), and avoid signing in on untrusted links or unlocked lab PCs |
| **Internet outage or storage quota limit** | Maintain synced offline local copies of `devices_clean.csv` and `helpdesk.db`, use open file formats (`.csv`, `.sql`), and monitor free quota |

---

## 6. Problem Faced, Solution, and Future Improvement

- **Problem Faced:** Two real bugs appeared during testing: (1) `devices_raw.csv` had a duplicate `D203` row with a missing status (`printer,,Lab A`) that would violate a SQLite primary key constraint, and (2) an early draft of `backup_estimator.py` failed with a `SyntaxError` on an unescaped newline inside a `print()` string.
- **How I Solved It:** I sorted rows so complete records took priority before deduplicating `device_id` (preserving the valid `Repair` record for `D203`), and fixed the escaped `\n` in `backup_estimator.py` then re-ran all four automated test cases to verify clean exit status and exact math.
- **What I Would Improve Next:** Add a simple web form connected to SQLite so students can submit tickets directly from `index.html`, allow `backup_estimator.py` to scan a real folder automatically instead of typing file sizes manually, and automate scheduled encrypted cloud backups.

---

## 7. Optional Challenge — Diagnosing Why the Page Won't Open on a Classmate's PC

Check in this exact order:
1. **Connection:** Confirm both computers are on the same campus Wi-Fi/LAN and that the network does not block device-to-device traffic (client isolation).
2. **IP Address:** Remember `localhost` (`127.0.0.1`) *always* refers to the computer you are sitting at. Find the host laptop's real LAN IP using `ipconfig` (Windows) or `ip a` (Linux/macOS), and have the classmate visit `http://<YOUR_LAN_IP>:8000` instead of `localhost`.
3. **Server & Firewall:** Confirm `python -m http.server 8000` is still running (listening on `0.0.0.0:8000`, not restricted to `127.0.0.1`) and check whether Windows Defender Firewall is blocking incoming port `8000`.
4. **HTTP Status:** Inspect the browser's response/DevTools Network tab — a timeout/refused connection points back to firewall or network routing, `404 Not Found` means the server *was* reached but the filename/path is wrong, and `200 OK` confirms the page loaded properly.
