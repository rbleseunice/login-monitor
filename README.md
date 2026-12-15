# Login Monitor

A simple Python tool that checks `/var/log/auth.log` for failed login attempts and prints an alert if there are too many.

## What It Does
- Reads `/var/log/auth.log` line by line without needing `sudo` (as long as your user is in the `adm` group).
- Counts how many times `"authentication failure"` appears and prints `ALERT` once it reaches 3 or more.
- Includes unit tests with `pytest` that use fake log files, so the logic is tested without touching real system logs.
- Runs in a lightweight Docker container, with a GitHub Actions workflow that runs the tests and builds the image.

## How to Run

### Run locally
```bash
python3 failed_login_monitor.py
```

### Run with Docker
```bash
docker build -t login-monitor .
docker run --rm -v /var/log/auth.log:/var/log/auth.log:ro login-monitor
```

The log is mounted read-only (`:ro`) so the container can read it but never modify it.

## Run the tests
```bash
pip install pytest
python3 -m pytest -v
```

## Sample output
```
Failed attempts: 3
ALERT: too many failed logins
```
