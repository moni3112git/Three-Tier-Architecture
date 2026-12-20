# Project-01: Building Scalable, Secure, and High-Performance Web Applications with AWS 3-Tier Architecture

## Project Overview
Deployed a Python Flask web application using AWS 3-Tier Architecture.

## AWS Services Used
- Amazon VPC
- Public and Private Subnets
- Internet Gateway
- NAT Gateway
- Amazon EC2
- Application Load Balancer
- Auto Scaling Group
- Amazon RDS (MySQL)
- Security Groups

## Application Features
- Flask-based web application
- Gunicorn application server
- MySQL database connectivity
- Feedback submission API
- Persistent feedback storage

## Architecture
The application follows a three-tier architecture:

1. Presentation Tier – Application Load Balancer
2. Application Tier – EC2 instances running Flask and Gunicorn
3. Database Tier – Amazon RDS MySQL

## Application Testing
- Flask health check: Successful
- RDS connectivity: Successful
- Feedback submission: HTTP 201 CREATED
- Database record verification: Successful

## Live Application
[Open Live Application](http://project-01-alb-699686371.ap-south-1.elb.amazonaws.com/)

## Repository
https://github.com/moni3112git/Three-Tier-Architecture
