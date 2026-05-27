# Database Models

## User

- id
- github_id
- username
- avatar_url

## Course

- id
- name
- owner_id

## Assignment

- id
- course_id
- name
- config_path

## StudentRepo

- id
- assignment_id
- user_id
- repo_full_name
- last_push
- last_ci_status

## CIStatus

- id
- repo_id
- workflow_run_id
- status
- conclusion
