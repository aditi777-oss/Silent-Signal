FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1 \
    STREAMLIT_SERVER_HEADLESS=true \
    STREAMLIT_SERVER_PORT=8501 \
    STREAMLIT_SERVER_ADDRESS=0.0.0.0 \
    STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

WORKDIR /app

RUN useradd --create-home --uid 10001 appuser

COPY . .

RUN if [ -f requirements.txt ]; then \
        req=requirements.txt; \
    elif [ -f src/backend/requirements.txt ]; then \
        req=src/backend/requirements.txt; \
    else \
        echo "No requirements.txt found." && exit 1; \
    fi \
    && pip install --upgrade pip \
    && pip install -r "$req" \
    && mkdir -p /app/data/uploads /app/src/backend/data/uploads \
    && chown -R appuser:appuser /app

USER appuser

EXPOSE 8501

HEALTHCHECK --interval=30s --timeout=5s --start-period=25s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8501/_stcore/health')"

CMD ["python", "docker/docker_start.py"]
