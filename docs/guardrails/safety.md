# Guardrails & Safety

Maddy includes mechanisms to ensure robust and safe operation.

## 1. Resilience
**File**: `src/guardrails/resilience.py`

### Circuit Breaker
- Prevents cascading failures.
- **Logic**: If a tool fails `N` times consecutively, the agent halts execution.
- **Goal**: Stop infinite error loops (e.g., repeating a bad API call).

### Retries
- Powered by `tenacity`.
- Automatically retries transient errors (like network timeouts) with exponential backoff.

## 2. Safety
**File**: `src/guardrails/safety.py`

### Content Filtering
- Checks input and output against a list of blocked keywords or patterns.
- **Action**: Redacts sensitive info or blocks unsafe responses.

### Schema Validation
- Uses Pydantic to strictly validate structure of tool inputs and outputs, preventing injection attacks or malformed data crashes.
