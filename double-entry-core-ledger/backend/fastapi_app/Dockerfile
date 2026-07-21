# NOTE: build context for this image is `backend/` (see docker-compose.yml),
# so both fastapi_app/ and shared/ are visible to this Dockerfile.
FROM python:3.12-slim

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 SHARED_PATH=/app/shared

COPY fastapi_app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY fastapi_app/ .
COPY shared/ /app/shared

EXPOSE 8001
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]
