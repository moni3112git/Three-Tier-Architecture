# AWS 3-Tier Architecture Project

## Project Overview
This project demonstrates the deployment of a Python Flask web application using AWS 3-Tier Architecture.

## Architecture
The project follows three layers:

1. **Presentation Layer:** Application access through an Application Load Balancer.
2. **Application Layer:** Python Flask application hosted on Amazon EC2.
3. **Database Layer:** Amazon RDS MySQL database.

## AWS Services Used
- Amazon VPC
- Amazon EC2
- Amazon RDS
- Application Load Balancer
- Auto Scaling
- Internet Gateway
- NAT Gateway
- Security Groups
- Route Tables

## Technologies
- Python
- Flask
- MySQL
- PyMySQL
- Gunicorn
- Git and GitHub

## Application Features
- Flask health-check endpoint.
- Feedback submission API.
- MySQL database integration.
- Environment-based database configuration.
- Input validation and error handling.

## Repository Structure
- `app.py` – Flask application
- `index.html` – Application interface
- `App.md` – Application documentation
- `DB.md` – Database documentation
- `proxy.md` – Proxy configuration documentation
- `nginx.conf` – Nginx configuration
- `.gitignore` – Git ignored files

## Deployment
The application was deployed on Amazon EC2 and connected to Amazon RDS.

## Project Region
AWS Asia Pacific (Mumbai) – ap-south-1
