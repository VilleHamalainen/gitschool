# Backend Structure

```
backend/
├── main.py
├── api/
│   ├── auth.py
│   ├── courses.py
│   ├── assignments.py
│   ├── repos.py
│   ├── dashboard.py
│   └── webhooks.py
├── services/
│   ├── repo_provisioner.py
│   ├── template_expander.py
│   ├── teacher_zone_patcher.py
│   ├── student_repo_syncer.py
│   ├── dashboard_aggregator.py
│   └── github_webhooks.py
├── models/
│   ├── user.py
│   ├── course.py
│   ├── assignment.py
│   ├── student_repo.py
│   └── ci_status.py
└── db/
    ├── base.py
    ├── session.py
    └── migrations/
```
