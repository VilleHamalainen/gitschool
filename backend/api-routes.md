# API Routes

## Auth

- `GET /auth/login`
- `GET /auth/callback`

## Courses

- `GET /courses`
- `POST /courses`
- `GET /courses/{id}`

## Assignments

- `POST /courses/{id}/assignments`
- `GET /assignments/{id}`

## Repos

- `POST /assignments/{id}/join`
- `GET /repos/{id}`

## Dashboard

- `GET /dashboard/course/{id}`
- `GET /dashboard/assignment/{id}`

## Webhooks

- `POST /webhooks/github`
