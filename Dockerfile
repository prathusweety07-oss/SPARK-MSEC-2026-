FROM python:3.12-slim

# Prevent Python from writing .pyc files and enable unbuffered logging
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=5000

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY SPARK/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source
COPY SPARK /app

# Create uploads directory and non-root user
RUN mkdir -p /app/SPARK/uploads && \
    useradd -m -u 1000 sparkuser && \
    chown -R sparkuser:sparkuser /app

USER sparkuser
WORKDIR /app

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=10s --start-period=15s --retries=3 \
    CMD curl -f http://127.0.0.1:${PORT:-5000}/api/health || exit 1

CMD ["sh", "-c", "cd SPARK && gunicorn app:app --workers 2 --threads 4 --worker-class gthread --bind 0.0.0.0:${PORT:-5000} --timeout 120"]
