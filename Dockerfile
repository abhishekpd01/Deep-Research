# Use a slim Python base image
FROM python:3.12-slim-bookworm

# Install uv from the official image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Set the working directory in the container
WORKDIR /app

# Enable bytecode compilation
ENV UV_COMPILE_BYTECODE=1

# Copy the dependency files first to leverage Docker caching
COPY requirements.txt ./

# Install dependencies using uv
# Note: we use --system to install to the system Python environment directly since we are inside a container
RUN uv pip install --system --no-cache -r requirements.txt

# Copy the rest of the application files
COPY . .

# Expose the default port for HF Spaces (7860)
EXPOSE 7860

# Set environment variable for Gradio to run in headless/production mode
ENV GRADIO_SERVER_NAME="0.0.0.0"
ENV SYSTEM="spaces"

# Command to run the application
CMD ["python", "app.py"]
