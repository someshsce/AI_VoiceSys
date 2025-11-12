# Use an official Ubuntu as a parent image
FROM ubuntu:24.04

# Set environment variables to non-interactive
ENV DEBIAN_FRONTEND=noninteractive

# Install basic dependencies
RUN apt-get update && apt-get upgrade -y && \
    apt-get install -y \
    build-essential \
    python3-dev \
    git \
    swig \
    liblapack-dev \
    libatlas-base-dev \
    curl \
    ffmpeg \
    portaudio19-dev \
    python3-pyaudio \
    sox && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# Install pip and upgrade it
RUN apt-get update && \
    apt-get install -y python3-pip && \
    python3 -m pip install --upgrade pip setuptools

# Copy the requirements.txt file into the container at /usr/src/app
WORKDIR /usr/src/app
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Install ollama
RUN curl -fsSL https://ollama.com/install.sh | sh

# Install the gemma:2b model using ollama
RUN ollama push gemma:2b

# Copy the current directory contents into the container at /usr/src/app
COPY . .

# Run main.py when the container launches
CMD ["python3", "./main.py"]
