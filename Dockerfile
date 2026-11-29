 
# Use Python 3.10 as the base image
FROM python:3.10-slim
 
# Prevent Python from creating .pyc files
ENV PYTHONDONTWRITEBYTECODE=1
 
# Display Python output immediately
ENV PYTHONUNBUFFERED=1
 
# Set the working directory inside the container
WORKDIR /app
 
# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*
 
# Copy requirements first
COPY requirements.txt .
 
# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt
 
# Copy project files
COPY . .
 
# Expose Django's port
EXPOSE 8000
 
# Start Django server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
 