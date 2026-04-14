# Containerization and Deployment of a Machine Learning API

## 📝 Project Description
This project demonstrates a complete MLOps workflow for deploying a Machine Learning model using Docker. It covers model training, API development using FastAPI, containerization, and cloud deployment via Docker Hub.


---

## Tasks Performed

### 1. Model Development
Created a **Linear Regression** model in `model.py` that predicts house prices based on square footage. The model is trained on a simple dataset and includes terminal logging to verify successful training.

### 2. API Implementation
Developed a REST API using **FastAPI** in `app.py`.
- **Endpoint 1 (`/`):** A home route to check API status.
- **Endpoint 2 (`/predict`):** A prediction route that takes a `size` parameter and returns the estimated price.

### 3. Containerization
- Authored a `Dockerfile` to create a reproducible environment.
- Configured the container to install dependencies from `requirments.txt`.
- Exposed port `8000` for API access.

### 4. Docker Hub Deployment
- Tagged the local image as `msaad4321/ml-api-image:v1`.
- Pushed the image to a public repository on Docker Hub.
- Verified deployment by pulling the image to a fresh environment.

---

##  Project Structure
├── app.py              # FastAPI application
├── model.py            # ML Model training script
├── Dockerfile          # Docker configuration instructions
├── requirments.txt     # Python library dependencies
├── commands.txt        # All executed terminal commands
└── README.md           # Project documentation

## Github link:
https://github.com/saaad16/Docker-Based-ML-Deployment.git

## DockerHUb:
https://hub.docker.com/repository/docker/msaad4321/ml-api-image/general 