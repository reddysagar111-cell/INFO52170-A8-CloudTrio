# CloudTrio – Cloud Migration Readiness Dashboard

## INFO 52170 – Assessment 8

CloudTrio is a Scrum-based cloud application project developed for INFO 52170 – Cloud and Infrastructure Project Management.

The project demonstrates how a team can plan, develop, test, containerize, and deploy a web application using Scrum, Git, GitHub Actions, Docker, and Amazon Web Services.

---

## Team Members and Scrum Roles

| Team Member | GitHub Username | Scrum Role |
|---|---|---|
| Shiva Sagar Reddy Gaddam | reddysagar111-cell | Product Owner and Developer |
| Delina Kakugu | dkakugu-jpg | Scrum Master and Developer |
| Julian Caballero Ubaque | juliancaballerou-arch | Developer |

All team members also contributed directly to application development.

---

## Project Goal

The Cloud Migration Readiness Dashboard helps stakeholders review the readiness of a cloud migration project.

The application provides:

- A project overview home page
- Scrum team and role information
- An interactive cloud migration readiness checklist
- Responsive application styling
- Automated Flask route testing
- Application health-status validation
- Continuous integration with GitHub Actions
- Docker containerization
- AWS EC2 deployment

---

## Product Backlog

The project was organized into nine user stories completed across two Scrum sprints.

### Sprint 1

| User Story | Feature | Owner |
|---|---|---|
| US1 | CloudTrio home page | Shiva Sagar Reddy Gaddam |
| US2 | Team members and Scrum roles page | Delina Kakugu |
| US3 | Migration-readiness checklist | Julian Caballero Ubaque |
| US4 | Responsive navigation and styling | Delina Kakugu |
| US5 | Automated application tests | Julian Caballero Ubaque |
| US6 | GitHub Actions CI pipeline | Shiva Sagar Reddy Gaddam |

### Sprint 2

| User Story | Feature | Owner |
|---|---|---|
| US7 | Application health-status endpoint | Julian Caballero Ubaque |
| US8 | Docker containerization | Delina Kakugu |
| US9 | AWS EC2 deployment | Shiva Sagar Reddy Gaddam |

All nine user stories were completed.

The detailed Product Backlog is available here:

[View Product Backlog](docs/product-backlog.md)

---

## Application Features

### Home Page

The home page introduces the Cloud Migration Readiness Dashboard and explains the overall project workflow:

1. Plan
2. Build and Test
3. Containerize
4. Deploy

### Team Page

The Team page displays the CloudTrio members, GitHub usernames, Scrum roles, and project responsibilities.

### Migration Readiness Checklist

The interactive checklist allows users to review important cloud migration activities and track completion progress.

### Health Endpoint

The application includes a health-status endpoint:

```text
/health