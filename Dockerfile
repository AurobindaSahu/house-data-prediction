# use official Python 3.11 slim image as base
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Copy the joblib
COPY california1.joblib .

# Copy all project files into container
COPY california_app_ui.py .

# Install Python dependecies
RUN pip install --no-cache-dir -r requirements.txt

# Expose port FASTAPI will run on
EXPOSE 8000

# Command to run FASTAPI with uvicorn
CMD ["uvicorn","california_app_ui:app","--host","0.0.0.0","--port","8000"]