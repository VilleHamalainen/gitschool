# Assignment Config Schema (`config.yml`)

## Example

```yaml
assignment:
  name: oop-assignment
  template: template/
  tests: tests/
  protected:
    - teacher-materials/**
```

## Fields

### assignment.name
Human-readable identifier.

### assignment.template
Path to starter code.

### assignment.tests
Path to CI tests.

### assignment.protected
Glob patterns defining teacher-owned zones.

## Rules

- Protected zones are overwritten during update propagation.
- Student zones are never touched.
- Tests may be copied or referenced depending on mode.
