# GitHub-Native Classroom Orchestration System

This project provides a lightweight, GitHub-native alternative to GitHub Classroom.  
It focuses on repository orchestration, update propagation, and unified dashboards.

## Core Idea

A system that manages:

- student onboarding
- assignment template expansion
- teacher → student update propagation
- unified dashboards for repos, CI status, and PRs

The system does **not** replace CI, LMS, or grading systems.  
It orchestrates GitHub repositories.

## Features

- GitHub OAuth onboarding
- Automatic student repo provisioning
- Assignment templates with teacher/student zones
- Update propagation via PRs
- Unified dashboard for all student repos
- Webhook-driven metadata updates

## Architecture

- Backend: FastAPI (Python)
- Frontend: Server-rendered HTML + HTMX
- Storage: PostgreSQL or SQLite
- GitHub integration: GitHub API + webhooks

See `docs/architecture.md` for details.

## Status

MVP in progress.  
See `docs/roadmap.md` for development phases.
