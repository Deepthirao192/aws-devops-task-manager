# CI/CD Pipeline with GitHub Actions and Docker

## 1. Project Overview

This project demonstrates the implementation of a Continuous Integration and Continuous Deployment (CI/CD) pipeline for a Flask-based Task Manager application using GitHub Actions and Docker.

The pipeline automatically tests the application, builds a Docker image, and pushes the image to Docker Hub whenever code is pushed to the main branch.

The published Docker image is then deployed on an AWS EC2 instance.

## 2. Objectives

- Automate application testing.
- Containerize the Flask application using Docker.
- Automate Docker image building and publishing.
- Implement CI/CD using GitHub Actions.
- Deploy the Docker image on AWS EC2.

## 3. Technologies Used

- AWS EC2 – Application deployment
- Amazon Linux 2023 – Operating system
- Python 3.11 – Application development
- Flask – Web framework
- Docker – Containerization
- Docker Compose – Container configuration
- Git and GitHub – Version control
- GitHub Actions – CI/CD automation
- Docker Hub – Docker image repository

## 4. Project Implementation

1. Developed a Flask-based Task Manager application.
2. Created a Dockerfile to containerize the application.
3. Created Python unit tests to verify application functionality.
4. Configured Docker Compose for application services.
5. Created a GitHub Actions workflow to execute automated tests.
6. Configured the workflow to build and push Docker images to Docker Hub.
7. Pulled the published Docker image onto AWS EC2.
8. Deployed and tested the application using Docker.

## 5. CI/CD Workflow

Code Push to GitHub
↓
GitHub Actions Triggered
↓
Install Python Dependencies
↓
Run Automated Tests
↓
Build Docker Image
↓
Push Image to Docker Hub
↓
Pull Image on AWS EC2
↓
Deploy Task Manager Application

## 6. Project Links

**GitHub Repository:**  
https://github.com/Deepthirao192/aws-devops-task-manager

**Docker Hub Repository:**  
https://hub.docker.com/r/deepthirao192/devops-task-manager

## 7. Result

Successfully implemented a CI/CD pipeline using GitHub Actions and Docker. Automated application tests passed, the Docker image was successfully built and published to Docker Hub, and the application was deployed and verified on AWS EC2.

## 8. Conclusion

This project provided practical experience in application testing, Docker containerization, CI/CD automation, version control, Docker image management, and cloud deployment using AWS EC2.
