# Official slim Python image as the base
FROM python:3.12-slim

# Don't write .pyc files and show print/log output right away
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies first so Docker can cache this layer between code changes
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the project (app code, templates, static files, data/)
COPY . .

# Flask listens on port 5000 inside the container
EXPOSE 5000

CMD ["python", "app.py"]
