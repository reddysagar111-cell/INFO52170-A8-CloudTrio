# CloudTrio Scrum Artifacts

## Project Information

**Course:** INFO 52170 – Cloud and Infrastructure Project Management
**Assessment:** Assessment 8 – Scrum Team Simulation for Cloud Migration
**Team:** CloudTrio

## Scrum Team

| Team Member | Scrum Role |
|---|---|
| Shiva Sagar Reddy Gaddam | Product Owner and Developer |
| Delina Kakugu | Scrum Master and Developer |
| Julian Caballero Ubaque | Developer |

All team members contributed as developers while also performing their assigned Scrum responsibilities.

---

# Sprint 1

## Sprint Goal

Develop the core CloudTrio web application, implement the main application features, establish automated testing, and configure the GitHub Actions CI pipeline.

## Sprint 1 Backlog

| User Story | Description | Owner | Status |
|---|---|---|---|
| US1 | Create the CloudTrio home page | Shiva Sagar Reddy Gaddam | Completed |
| US2 | Create the team members and Scrum roles page | Delina Kakugu | Completed |
| US3 | Create the migration-readiness checklist | Julian Caballero Ubaque | Completed |
| US4 | Add responsive navigation and styling | Delina Kakugu | Completed |
| US5 | Create automated application tests | Julian Caballero Ubaque | Completed |
| US6 | Configure the GitHub Actions CI pipeline | Shiva Sagar Reddy Gaddam | Completed |

---

## Sprint 1 Daily Standup Log

### Standup 1

#### Shiva Sagar Reddy Gaddam
**Yesterday / Completed:** Created and maintained the Product Backlog and established the initial project structure and team roles.
**Today / Planned:** Develop the CloudTrio home page and confirm that the Flask application runs successfully.
**Blockers:** No blockers.

#### Delina Kakugu
**Yesterday / Completed:** Synchronized the repository and reviewed the Product Backlog and assigned Scrum responsibilities.
**Today / Planned:** Develop the Team page displaying all CloudTrio members and their Scrum roles.
**Blockers:** Initial Python virtual-environment activation issue on Windows, which was resolved.

#### Julian Caballero Ubaque
**Yesterday / Completed:** Synchronized the repository and reviewed the migration-readiness requirements.
**Today / Planned:** Develop the interactive cloud migration readiness checklist.
**Blockers:** No blockers.

### Standup 2

#### Shiva Sagar Reddy Gaddam
**Yesterday / Completed:** Completed the CloudTrio home page and merged the feature into `main` using a no-fast-forward merge.
**Today / Planned:** Review integration of the Team and Checklist features and prepare the CI workflow.
**Blockers:** No blockers.

#### Delina Kakugu
**Yesterday / Completed:** Completed the Team page showing the Product Owner, Scrum Master, developers, and GitHub usernames.
**Today / Planned:** Improve responsive navigation and styling across the application.
**Blockers:** No blockers after resolving the local Python environment setup.

#### Julian Caballero Ubaque
**Yesterday / Completed:** Completed the migration-readiness checklist and verified its interactive progress functionality.
**Today / Planned:** Create automated Flask route tests for the Home, Team, Checklist, and unknown-route behaviour.
**Blockers:** No blockers.

### Standup 3

#### Shiva Sagar Reddy Gaddam
**Yesterday / Completed:** Integrated the Sprint 1 feature branches and began configuring GitHub Actions.
**Today / Planned:** Resolve CI linting/testing issues and obtain a successful GitHub Actions run.
**Blockers:** Initial CI runs failed because of linting issues and an incorrect automated test path. These issues were corrected.

#### Delina Kakugu
**Yesterday / Completed:** Completed responsive mobile styling and verified navigation across the application pages.
**Today / Planned:** Support Sprint 1 integration testing and verify the combined application.
**Blockers:** No blockers.

#### Julian Caballero Ubaque
**Yesterday / Completed:** Added automated Flask tests and confirmed all four initial tests passed locally.
**Today / Planned:** Support CI validation and confirm tests also execute successfully through GitHub Actions.
**Blockers:** No blockers.

---

## Sprint 1 Review

The team demonstrated the completed CloudTrio application at the end of Sprint 1.

Completed functionality included:

- CloudTrio home page.
- Scrum team and roles page.
- Interactive cloud migration readiness checklist.
- Responsive navigation and styling.
- Automated Flask application tests.
- GitHub Actions continuous integration workflow.
- Successful CI execution after correcting linting and test-path issues.

### Incomplete Work

No Sprint 1 user stories remained incomplete at the end of the sprint.

### Demo Feedback

The integrated Home, Team, Checklist, responsive interface, automated tests, and CI workflow operated as expected. The team agreed to proceed to deployment preparation in Sprint 2.

The Sprint 1 goal was achieved. The core application was functional, tested, integrated through Git feature branches, and validated through automated CI.

---

## Sprint 1 Retrospective

### What Went Well

- Each team member worked on separate feature branches.
- No-fast-forward merges preserved clear branch history.
- Team members regularly synchronized with `main`.
- Automated tests detected application problems before later deployment work.
- GitHub Actions provided automated code-quality and test validation.

### What Could Be Improved

- Local Python environments differed between team members and caused initial setup delays.
- CI linting requirements should have been checked locally before the first workflow run.
- Team members could have coordinated environment setup earlier.

### Actions for Sprint 2

- Synchronize all members before beginning Sprint 2 work.
- Validate changes locally before pushing them.
- Continue using separate feature branches and no-fast-forward merges.
- Verify deployment components incrementally before the final AWS deployment.

---

# Sprint 2

## Sprint Goal

Prepare CloudTrio for deployment by adding an application health endpoint, containerizing the application with Docker, and deploying the completed system to AWS EC2.

## Sprint 2 Backlog

| User Story | Description | Owner | Status |
|---|---|---|---|
| US7 | Add an application health-status endpoint | Julian Caballero Ubaque | Completed |
| US8 | Package the application using Docker | Delina Kakugu | Completed |
| US9 | Deploy the completed application to AWS EC2 | Shiva Sagar Reddy Gaddam | Completed |

---

## Sprint 2 Daily Standup Log

### Standup 1

#### Shiva Sagar Reddy Gaddam
**Yesterday / Completed:** Confirmed Sprint 1 features and CI were merged successfully into `main`.
**Today / Planned:** Coordinate Sprint 2 work and prepare for the AWS EC2 deployment.
**Blockers:** No blockers.

#### Delina Kakugu
**Yesterday / Completed:** Synchronized the completed Sprint 1 repository and reviewed the Docker containerization requirements.
**Today / Planned:** Prepare Docker Desktop and begin the Docker containerization feature.
**Blockers:** Docker Desktop was installed but the Docker Linux engine was initially not running. The issue was resolved by starting Docker Desktop.

#### Julian Caballero Ubaque
**Yesterday / Completed:** Synchronized the Sprint 1 repository and reviewed the health-status requirement.
**Today / Planned:** Implement the `/health` endpoint and add an automated health-endpoint test.
**Blockers:** No blockers.

### Standup 2

#### Shiva Sagar Reddy Gaddam
**Yesterday / Completed:** Reviewed Sprint 2 progress and integrated the health-status feature into `main`.
**Today / Planned:** Prepare AWS Learner Lab resources and validate the final Dockerized application before deployment.
**Blockers:** No blockers.

#### Delina Kakugu
**Yesterday / Completed:** Created the Dockerfile and `.dockerignore`, built the `cloudtrio-app` image, and ran the application successfully in a Docker container.
**Today / Planned:** Verify the Docker application in the browser and push the Docker feature branch for integration.
**Blockers:** Docker engine startup issue was resolved; no remaining blockers.

#### Julian Caballero Ubaque
**Yesterday / Completed:** Implemented `/health`, verified the healthy JSON response, and increased the automated test suite to five passing tests.
**Today / Planned:** Synchronize with `main` after the feature is integrated and assist with final validation.
**Blockers:** No blockers.

### Standup 3

#### Shiva Sagar Reddy Gaddam
**Yesterday / Completed:** Integrated Docker containerization and launched the AWS EC2 instance with the required security-group configuration.
**Today / Planned:** Install Docker and Git on EC2, clone the repository, build the Docker image, run the container on HTTP port 80, and validate public access.
**Blockers:** No blockers.

#### Delina Kakugu
**Yesterday / Completed:** Docker containerization was successfully merged into `main`.
**Today / Planned:** Synchronize with the final Sprint 2 repository and assist with deployment validation and Scrum documentation.
**Blockers:** No blockers.

#### Julian Caballero Ubaque
**Yesterday / Completed:** Health-status feature was merged and verified as part of the integrated application.
**Today / Planned:** Synchronize with the final repository and support final application testing.
**Blockers:** No blockers.

---

## Sprint 2 Review

The team demonstrated the completed cloud deployment at the end of Sprint 2.

Completed functionality included:

- Application health-status endpoint.
- Five passing automated Flask tests.
- Dockerfile and `.dockerignore`.
- Successful Docker image build.
- CloudTrio application running successfully in a Docker container.
- Amazon Linux 2023 EC2 instance.
- Security group configured with SSH TCP 22 restricted to the administrator and HTTP TCP 80 for public application access.
- Dockerized CloudTrio application deployed on EC2.
- Application successfully accessed through the EC2 public IPv4 address.

### Incomplete Work

No Sprint 2 user stories remained incomplete at the end of the sprint.

### Demo Feedback

The health endpoint, Docker container, and AWS-hosted application were successfully demonstrated. The application was accessible through the EC2 public IPv4 address and the team accepted the deployment as complete.

The Sprint 2 goal was achieved and the complete CloudTrio application was successfully containerized and deployed to AWS.

---

## Sprint 2 Retrospective

### What Went Well

- Sprint 1 CI and automated testing provided confidence before deployment.
- The health endpoint provided a simple way to verify application availability.
- Docker ensured that the same application could run locally and on AWS EC2.
- Security-group rules exposed only the required SSH and HTTP traffic.
- Feature branches and no-fast-forward merges preserved individual team contributions.
- Team members synchronized their repositories after each integrated feature.

### What Could Be Improved

- Docker Desktop should have been started and validated before beginning Docker work.
- AWS and Docker prerequisites could have been checked before Sprint 2 began.
- More deployment automation could reduce the number of manual EC2 setup steps.

### Future Improvements

- Automate Docker image deployment through the CI/CD pipeline.
- Add HTTPS using a domain and TLS certificate.
- Add application monitoring and centralized logging.
- Expand automated tests to cover additional interface and deployment scenarios.
- Consider infrastructure-as-code for repeatable AWS provisioning.

---

# Final Sprint Status

All nine Product Backlog user stories were completed across the two Scrum sprints.

The final CloudTrio solution includes:

- Scrum planning and Product Backlog management.
- Feature-branch development.
- No-fast-forward Git integration.
- Automated Flask testing.
- GitHub Actions CI.
- Docker containerization.
- AWS EC2 deployment.
- Public application access and application health validation.