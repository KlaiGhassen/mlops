FROM python:3.11-slim

# set working directory
WORKDIR /app

# Copy dependency specification and install
COPY requirements.txt ./
RUN pip install --upgrade pip \
	&& pip install --no-cache-dir -r requirements.txt

# Copy application code and assets (including model.joblib)
COPY . /app

# Expose the port uvicorn will listen on
EXPOSE 8000

# Use a simple, explicit command to run the FastAPI app with uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]