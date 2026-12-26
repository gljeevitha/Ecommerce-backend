# Stage 1: Builder
FROM python:3.12-slim AS builder

WORKDIR /build

COPY requirements.txt .

RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

COPY main.py database.py .

# Compile Python source into bytecode
RUN python -m compileall -b -q /build

# Stage 2: Runtime
FROM python:3.12-slim

WORKDIR /app

# Create non-root user
RUN groupadd -r appgroup && \
    useradd -r -g appgroup appuser

# Copy dependencies and application
COPY --from=builder /install /usr/local
COPY --from=builder --chown=appuser:appgroup /build /app

# Remove Python source files
RUN find /app -type f -name "*.py" -delete && \
    chown -R appuser:appgroup /app

USER appuser

EXPOSE 8000

# Docker health check
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/', timeout=3)"]
STOPSIGNAL SIGTERM
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]