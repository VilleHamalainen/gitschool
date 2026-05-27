# Update Propagation Algorithm

## Overview

Teacher pushes → backend detects → patches student repos.

## Steps

1. Clone teacher repo
2. Clone student repo
3. Identify protected zones from `config.yml`
4. Compute diff for protected zones only
5. Apply patch to student repo
6. Commit changes
7. Create PR

## Rules

- Student zones are never modified.
- Teacher zones are always overwritten.
- PR title includes assignment name and timestamp.
