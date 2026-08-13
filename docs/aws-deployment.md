# CloudTrio AWS EC2 Deployment

## Deployment Overview

The CloudTrio Cloud Migration Readiness Dashboard was deployed to an Amazon EC2 instance using Docker.

## AWS Configuration

- Instance Name: ShivaGaddam-A8-CloudTrio
- Instance Type: t2.micro
- Operating System: Amazon Linux 2023
- Application Platform: Docker
- Public HTTP Port: 80
- Container Port: 5000

## Security Group

Inbound traffic was limited to the traffic required by the application:

- SSH (TCP 22): restricted to the administrator's public IP address
- HTTP (TCP 80): allowed from 0.0.0.0/0

The Flask application port 5000 was not exposed directly through the EC2 security group.

## Deployment Process

1. Launched an Amazon Linux 2023 EC2 instance.
2. Configured SSH and HTTP security group rules.
3. Connected to the instance using SSH.
4. Installed Docker and Git.
5. Cloned the CloudTrio GitHub repository.
6. Built the Docker image:

   `docker build -t cloudtrio-app .`

7. Started the container and mapped EC2 port 80 to container port 5000:

   `docker run -d --name cloudtrio-container -p 80:5000 cloudtrio-app`

8. Verified the health endpoint returned a healthy status.
9. Verified the CloudTrio application was accessible through the EC2 public IPv4 address.

## Validation

The deployed application successfully served the CloudTrio dashboard, team page, migration checklist, and health-status endpoint from the EC2 instance.