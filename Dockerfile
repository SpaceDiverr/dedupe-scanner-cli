FROM python:3.10-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN addgroup --system --gid 1001 appuser && adduser --system --uid 1001 --gid 1001 appuser
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src/ ./src/
COPY data/ ./data/
RUN chown -R appuser:appuser /app
USER appuser
ENTRYPOINT ["python", "src/main.py"]
