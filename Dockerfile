# Use an official lightweight Python image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    ffmpeg \
    git \
    # dos2unix \
    build-essential \
    libsndfile1 \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements file and install
COPY requirements.txt .
# Clone NeMo repo and install
# RUN git clone https://github.com/AI4Bharat/NeMo.git && \
#     cd NeMo && \
#     git checkout nemo-v2 && \
    # dos2unix reinstall.sh && \
    # bash reinstall.sh

# RUN pip install --no-cache-dir fastapi uvicorn python-multipart
RUN pip install --no-cache-dir -r requirements.txt


# Copy application files
COPY . .

# Expose port for FastAPI
EXPOSE 8000

# Command to run the FastAPI app
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
