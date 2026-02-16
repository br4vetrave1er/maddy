# Orchestrator (Supervisor) Agent

The Orchestrator is the central decision maker in the Maddy system.

## Role
- **Router**: Decides which worker (Coder, Researcher) is best suited for the next step.
- **Synthesizer**: Combines results from workers into a final response.
- **Manager**: Ensures tasks are completed and can request corrections (e.g., asking Coder to fix failing tests).

## Implementation
- **File**: `src/agents/orchestrator.py`
- **Node**: `supervisor_node`
- **Model**: Gemini 2.0 Flash (Temperature 0)

## Prompts
Defined in `src/prompts/orchestrator.py`.
The system prompt instructs the Orchestrator to:
1.  Manage the conversation between workers (`Coder`, `Researcher`).
2.  Route tasks based on capabilities.
3.  Terminate with `FINISH` when the user request is satisfied.

## Output Schema
The Orchestrator outputs a structured `RouteResponse`:
```python
class RouteResponse(BaseModel):
    next: Literal["FINISH", "Coder", "Researcher"]
    response: str | None = None  # Conversational response to user
```
