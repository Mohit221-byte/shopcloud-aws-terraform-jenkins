# ShopCloud — End-to-End 2-Tier E-Commerce CI/CD Pipeline

A containerized 2-tier e-commerce application demonstrating Infrastructure as Code (IaC), containerization, and automated CI/CD deployment.

## Architecture & Tech Stack
* **Frontend:** HTML/CSS/JS served via Nginx (`shopcloud-frontend`)
* **Backend:** Python Flask REST API (`shopcloud-backend`)
* **Containerization:** Docker & Docker Compose
* **Infrastructure as Code:** Terraform (AWS EC2 & Security Groups via LocalStack)
* **CI/CD Automation:** Jenkins Declarative Pipeline integrated with GitHub

## CI/CD Pipeline Flow
1. **Checkout Code:** Pulls latest source code from GitHub (`main` branch).
2. **Build Docker Images:** Builds updated images for both Flask backend and Nginx frontend.
3. **Deploy Application:** Recreates and starts multi-container services using `docker-compose`.
4. **Health Check:** Validates live API readiness via `/health` endpoint.
