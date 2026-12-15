# Reproducible container skeleton for QuantumAgilityTSL
# Evidence-first: pin base image digests in production builds.

FROM python:3.12-slim

WORKDIR /app

# Copy application
COPY . .

# Install dependencies (pin versions in requirements.txt)
# RUN pip install --no-cache-dir -r requirements.txt

# Non-root user
RUN useradd -m appuser
USER appuser

EXPOSE 8000

# Default command (override in Helm values)
CMD ["python", "-m", "http.server", "8000"]
