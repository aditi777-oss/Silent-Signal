FROM python:3.12-slim
WORKDIR /app
COPY src/backend/requirements.txt .
RUN pip install -r requirements.txt
COPY src/ ./src/
CMD ["python", "src/backend/app.py"]