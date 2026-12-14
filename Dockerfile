FROM python:3.11-slim
WORKDIR /app
COPY failed_login_monitor.py .
CMD ["python", "failed_login_monitor.py"]
