# Testing Strategy

We use `pytest` for testing. Configuration is in `pyproject.toml`.

## Directory Structure
```
tests/
├── unit/           # Isolated component tests
├── integration/    # Full workflow tests
└── conftest.py     # Fixtures
```

## Running Tests
Run all tests:
```bash
pytest
```

Run specific test file:
```bash
pytest tests/integration/test_basic.py
```

## Types of Tests

### Unit Tests
- Test individual functions in `src/skills/` (e.g., verifying `clone_repo` calls subprocess).
- Test prompt templates.

### Integration Tests
- **End-to-End**: Spin up the `TestClient` for FastAPI.
- Simulate a full conversation: User -> API -> Graph -> Agent -> Tool -> Response.
- Verify state transitions (e.g., did Supervisor route to Researcher?).
