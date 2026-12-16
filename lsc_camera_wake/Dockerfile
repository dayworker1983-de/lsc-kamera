FROM python:3.12-slim-bookworm

ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir --only-binary=:all: -r /app/requirements.txt
COPY wake_tuya_camera.py tuya_account.py lifecycle.py runner.py /app/
CMD ["python", "-u", "/app/runner.py"]
