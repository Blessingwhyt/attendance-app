# Attendance Management System

## Application Description
A simple web application built with Python Flask and PostgreSQL. It allows users to record attendance and view attendance records.

## Technologies Used
- Python
- Flask
- PostgreSQL
- Docker
- Docker Compose

## How to Build and Run
Build the application:

docker compose build

Start the application:

docker compose up -d

Open your browser:

http://localhost:5000

Stop the application:

docker compose down

## Docker Volume and Data Persistence
The application uses a Docker volume named attendance_data to store PostgreSQL database files. This ensures that attendance records remain preserved even when containers are stopped or removed, provided the volume is not deleted.

## Container Communication
The Flask application and PostgreSQL database run in separate containers. Docker Compose creates a network that allows them to communicate. The web application connects to the database using the service name db.

## Starting with Docker Compose
Run:

docker compose up -d

To check running containers:

docker compose ps

## Docker Hub Repository
https://hub.docker.com/r/blessing89/attendance-app

Docker image:

blessing89/attendance-app:latest
