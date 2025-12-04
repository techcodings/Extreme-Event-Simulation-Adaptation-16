# ---------- 1. Base image ----------
FROM python:3.11-slim

# ---------- 2. Environment ----------
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    FLASK_ENV=production

# ---------- 3. Work directory ----------
WORKDIR /app

# ---------- 4. System deps (optional but useful) ----------
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
 && rm -rf /var/lib/apt/lists/*

# ---------- 5. Install Python deps ----------
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# ---------- 6. Copy application code ----------
COPY . .

# ---------- 7. Expose port ----------
EXPOSE 5000

# ---------- 8. Start command ----------
# If you have gunicorn in requirements.txt (recommended):
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]

# If you prefer plain Flask dev server, replace CMD with:
# CMD ["python", "app.py"]
