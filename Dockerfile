# Use Python 3.11 slim image as base
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# Copy requirements file first (for better Docker layer caching)
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Expose port 5000 (Flask default port)
EXPOSE 5000

# Set environment variable
ENV FLASK_APP=app.py
ENV PORT=5000

# Run the Flask application
CMD ["python", "app.py"]

