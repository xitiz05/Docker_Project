#Pull base image for Python
FROM python:3.8-slim

#Set working directory in the image
WORKDIR /app

#copy the current directory contents at /app in the Image
#here . is current working directory ie 1_First_App
COPY . /app

#run the application
CMD ["python", "app.py"]