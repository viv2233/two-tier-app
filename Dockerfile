#Use an official Python runtime as a parent image

FROM python:3.11-slim

#Set the working directory in the container

WORKDIR /app

#Copy the dependency file and install packages

#This step is cached, so it only runs if requirements.txt changes

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#Copy the application code into the container

COPY . .

#Inform Docker that the container listens on the specified port at runtime

EXPOSE 5000

#Run the application when the container launches

CMD ["python", "app.py"]
