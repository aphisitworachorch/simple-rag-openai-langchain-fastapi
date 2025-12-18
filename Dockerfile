# Stage 1: Build stage
FROM python:3.11-slim AS build

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install dependencies
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir --target=/app/dependencies -r requirements.txt

# Stage 2: Runtime stage
FROM gcr.io/distroless/python3-debian12

# Set working directory
WORKDIR /app

# Copy dependencies from build stage
COPY --from=build /app/dependencies /app/dependencies

# Copy application code
COPY . .

# Set PYTHONPATH to include the dependencies
ENV PYTHONPATH=/app/dependencies

# Expose the port the app runs on
EXPOSE 8000

# Command to run the application
# Since it's distroless, we use the python interpreter directly
CMD ["main.py"]
