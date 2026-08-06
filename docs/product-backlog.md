# CloudTrio Product Backlog

## Project Information

**Course:** INFO 52170 – Cloud and Infrastructure Project Management  
**Assessment:** Assessment 8 – Scrum Team Simulation for Cloud Migration  
**Team Name:** CloudTrio  

## Team Members and Scrum Roles

| Team Member | GitHub Username | Scrum Role |
|---|---|---|
| Shiva Sagar Reddy Gaddam | reddysagar111-cell | Product Owner and Developer |
| Delina Kakugu | dkakugu-jpg | Scrum Master and Developer |
| Julian Caballero Ubaque | juliancaballerou-arch | Developer |

All team members also contribute as developers.

## Product Goal

The Cloud Migration Readiness Dashboard is a simple Flask web application that helps stakeholders understand a cloud migration project, review the Scrum team, complete a migration-readiness checklist, and confirm that the deployed application is operating correctly.

## Product Backlog

| ID | User Story | Story Points | Priority | Sprint | Owner |
|---|---|---:|---|---|---|
| US1 | As a visitor, I want a home page explaining the cloud migration project, so that I understand the application's purpose. | 3 | High | Sprint 1 | Shiva Sagar Reddy Gaddam |
| US2 | As a stakeholder, I want to view the team members and Scrum roles, so that I know who is responsible for each project area. | 2 | High | Sprint 1 | Delina Kakugu |
| US3 | As a project user, I want an interactive migration-readiness checklist, so that I can track completed migration activities. | 5 | High | Sprint 1 | Julian Caballero Ubaque |
| US4 | As a mobile user, I want responsive navigation and styling, so that I can use the application on different screen sizes. | 3 | Medium | Sprint 1 | Delina Kakugu |
| US5 | As a developer, I want automated application tests, so that defects are identified before deployment. | 3 | High | Sprint 1 | Julian Caballero Ubaque |
| US6 | As a development team, we want a GitHub Actions pipeline that installs dependencies, lints the code, and runs tests, so that code quality is checked automatically. | 5 | High | Sprint 1 | Shiva Sagar Reddy Gaddam |
| US7 | As an administrator, I want a health-status endpoint, so that I can confirm the application is operating correctly. | 2 | Medium | Sprint 2 | Julian Caballero Ubaque |
| US8 | As a DevOps engineer, I want the application packaged in Docker, so that it runs consistently in different environments. | 5 | High | Sprint 2 | Delina Kakugu |
| US9 | As a stakeholder, I want the application deployed to AWS EC2, so that it can be accessed through a public IP address. | 5 | High | Sprint 2 | Shiva Sagar Reddy Gaddam |

## Sprint 1 Backlog

**Sprint 1 Goal:** Build the main application features and establish automated code-quality testing.

| Story | Feature | Owner | Points |
|---|---|---|---:|
| US1 | Home page | Shiva Sagar Reddy Gaddam | 3 |
| US2 | Team and Scrum roles page | Delina Kakugu | 2 |
| US3 | Migration-readiness checklist | Julian Caballero Ubaque | 5 |
| US4 | Responsive styling and navigation | Delina Kakugu | 3 |
| US5 | Automated tests | Julian Caballero Ubaque | 3 |
| US6 | GitHub Actions CI pipeline | Shiva Sagar Reddy Gaddam | 5 |

**Total Sprint 1 Story Points:** 21

## Sprint 2 Backlog

**Sprint 2 Goal:** Containerize the application, verify its health, and deploy it to AWS.

| Story | Feature | Owner | Points |
|---|---|---|---:|
| US7 | Health-status endpoint | Julian Caballero Ubaque | 2 |
| US8 | Docker containerization | Delina Kakugu | 5 |
| US9 | AWS EC2 deployment | Shiva Sagar Reddy Gaddam | 5 |

**Total Sprint 2 Story Points:** 12