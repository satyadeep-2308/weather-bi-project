# Base image
FROM python:3.13-slim

# Set working directory
WORKDIR /app

# Copy project files
COPY . .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Create data directories
RUN mkdir -p data/raw data/processed

# Set environment variables
ENV PYTHONUNBUFFERED=1

# Default command — runs the extract notebook
CMD ["jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace", "notebooks/01_extract.ipynb"]
