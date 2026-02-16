FROM python:3.11

# Install system dependencies
ENV PIP_BREAK_SYSTEM_PACKAGES=1
RUN apt-get update && apt-get install -y \
    git \
    curl \
    gnupg \
    && rm -rf /var/lib/apt/lists/*

# Install GitHub CLI: SKIPPED (Using Python requests instead)
# Set working directory
WORKDIR /app

# Copy requirements (we will create this next)
COPY requirements.txt .
RUN pip install --upgrade pip && \
    pip install --default-timeout=100 --no-cache-dir -r requirements.txt

# Copy source code
COPY src/ ./src/

# Set entrypoint
ENTRYPOINT ["python", "-m", "src.agent"]
