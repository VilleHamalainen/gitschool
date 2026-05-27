# Architecture Overview

## Purpose

Provide a GitHub-native orchestration layer for educational repositories.

## Components

### Backend (FastAPI)

Responsibilities:

- GitHub OAuth
- Course and assignment definitions
- Repo provisioning
- Update propagation engine
- Webhook receiver
- Dashboard data aggregation

Internal modules:

- RepoProvisioner
- TemplateExpander
- TeacherZonePatcher
- StudentRepoSyncer
- DashboardAggregator
- GitHubWebhookHandler

### Frontend (HTMX + server-rendered HTML)

Responsibilities:

- Course dashboard
- Assignment dashboard
- Student repo list
- CI status display
- PR status display

### Database

Tables:

- users
- courses
- assignments
- student_repos
- webhook_events
- ci_status_cache

### GitHub Integration

Uses:

- GitHub OAuth
- GitHub REST API
- GitHub webhooks
- GitHub Actions for CI (not replaced)

### Data Flow

1. Teacher defines assignment repo with `config.yml`
2. Student logs in → joins course
3. Backend provisions repo
4. Webhooks update metadata
5. Teacher pushes updates → backend patches student repos
6. Dashboard displays unified view
