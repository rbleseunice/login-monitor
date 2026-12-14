# Login Monitor

A simple Python tool that checks `/var/log/auth.log` for failed login attempts and sends an alert if there are too many.

## What It Does
- Reads `/var/log/auth.log` line by line without needing `sudo` (as long as your user has read access to system logs).
- Counts how many times `"authentication failure"` shows up and prints an `ALERT` once it hits 3 or more.
- Includes unit tests with `pytest` so you can test the logic safely without touching real system logs.
- Runs inside a lightweight Docker container and includes a GitHub Actions workflow to check tests and builds automatically.

## How to Run

### Run Locally
```bash
python3 failed_login_monitor.py
