# GitHub Classroom — New Version (Buildable Plan)

## Core Philosophy

You are building:

**A GitHub‑native orchestration layer for educational repositories.**

Your differentiator:

- ownership‑aware repo orchestration
- teacher zones vs student zones
- templates
- update propagation
- unified dashboards

Not an LMS.  
Not a CI system.  
Not a grading platform.

---

# MVP Architecture

## Backend — FastAPI + Python

Reasons:

- excellent GitHub API libraries
- strong scripting + automation ecosystem
- async support
- easy Git operations
- ideal for orchestration logic

### Backend responsibilities

- GitHub OAuth login
- course + assignment definitions
- repo provisioning
- update propagation engine
- metadata aggregation
- webhook receiver

### Internal components

- RepoProvisioner
- TemplateExpander
- TeacherZonePatcher
- StudentRepoSyncer
- DashboardAggregator
- GitHubWebhookHandler

---

## Frontend — Start Simple

Use:

- server-rendered HTML
- HTMX

React only later if needed.

---

# MVP Feature Breakdown

## 1. Student Onboarding

Flow:

1. GitHub OAuth login
2. Student clicks “Join course”
3. Backend:
   - creates repo
   - sets permissions
   - initializes workspace
   - triggers CI

---

## 2. Assignment Templates

### Teacher repo structure

```
oop-assignment/
├── teacher-materials/   ← teacher-only
├── template/            ← starter code
├── tests/               ← CI tests
├── .github/             ← workflows
└── config.yml           ← structure + rules
```

### Example config.yml

```yaml
assignment:
  name: oop-assignment
  template: template/
  tests: tests/
  protected:
    - teacher-materials/**
```

---

## 3. Update Distribution

Teacher pushes a fix → backend detects → patches student repos.

Rules:

- only teacher-owned zones are patched
- student zones untouched
- PR created automatically

### Patch algorithm (simple version)

1. Clone teacher repo
2. Clone student repo
3. Compare teacher zones
4. Apply diff
5. Commit + PR

---

## 4. Unified Repo Dashboard

Columns:

- Student
- Repo
- Tests
- Last Push
- PRs

Data sources:

- GitHub API
- Webhooks
- DB cache

---

# What Not to Build

Avoid:

- your own CI
- your own grading engine
- your own IDE
- your own LMS
- your own discussion system
- your own auth system beyond GitHub OAuth

Your system orchestrates GitHub — nothing more.

---

# Development Roadmap (4–6 Weeks)

## Week 1 — Foundations

- FastAPI skeleton
- GitHub OAuth
- DB models
- Basic HTMX UI

## Week 2 — Provisioning Engine

- create repo from template
- set permissions
- store metadata
- webhook receiver

## Week 3 — Dashboard

- list students + repos
- show CI status
- show last push
- show open PRs

## Week 4 — Update Propagation

- detect teacher repo changes
- patch teacher zones
- create PRs

## Week 5 — Polish

- UI improvements
- retry logic
- error handling
- logging

## Week 6 — Beta Test

- run with one real course

---

# Optional Future Features

- rubric-based grading
- inline feedback
- multi-teacher support
- analytics
- React UI
- LTI integration

---

# Final Takeaway

You are building:

**A GitHub-native orchestration layer for educational repositories with ownership-aware syncing and unified visibility.**

Small. Focused. Valuable.
