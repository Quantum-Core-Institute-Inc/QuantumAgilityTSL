# Reproducible and signable container for QuantumAgilityTSL
# Build with: docker build -t quantumagilitytsl:latest .
# Sign with cosign: cosign sign --key cosign.key quantumagilitytsl:latest

FROM python:3.12-slim@sha256:exampledigest  # Pin digest in production

WORKDIR /app

# Copy only necessary files
COPY *.py ./
COPY quantumagility/ quantumagility/
COPY templates/ templates/
COPY static/ static/ 2>/dev/null || true

# Install pinned dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Non-root user
RUN useradd -m -u 1000 appuser
USER appuser

EXPOSE 8000

# Healthcheck
HEALTHCHECK --interval=30s --timeout=3s CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
