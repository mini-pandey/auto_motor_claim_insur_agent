
# 1. Start from a lightweight official Python base image
FROM python:3.12-slim

# 2. Prevent Python from writing .pyc files and enable unbuffered console logs
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# 3. Set the working directory inside the container
WORKDIR /app

# 4. Copy only requirements first to leverage Docker layer caching
COPY requirements.txt .

# 5. Install Python dependencies without caching wheels to keep image size small
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# 6. Create a non-root user for security and switch to it
RUN adduser --disabled-password --gecos "" appuser
COPY --chown=appuser:appuser . .
USER appuser

# 7. Document the port the application listens on
EXPOSE 8000

# 8. Define the command to run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]