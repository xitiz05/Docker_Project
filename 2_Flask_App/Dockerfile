# Pull base image for Python
FROM python:3.8-slim

# Set working directory in the Image
WORKDIR /app

# Copy the requirements file into the Image
COPY requirements.txt /app/requirements.txt

# Install the dependencies from the requirements file
RUN pip install --no-cache-dir -r requirements.txt

# Copy the current directory contents at /app in the Image
COPY . /app

#Run the application
CMD ["python", "app.py"]