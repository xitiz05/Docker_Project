# Newer Python (3.9 is end-of-life)
FROM python:3.12-slim

# Show Python logs immediately in `docker logs`, and skip .pyc files
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Install dependencies first so Docker can cache this layer
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY . .

# Default DB settings (can be overridden at run time)
ENV DB_HOST=mysql_container \
    DB_USER=user \
    DB_NAME=demodb

EXPOSE 5000

CMD ["python", "app.py"]