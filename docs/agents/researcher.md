# Researcher Agent

The Researcher is a specialized worker focused on information retrieval.

## Role
- Searching the web for real-time information.
- Summarizing search results.
- Providing citations.

## Implementation
- **File**: `src/agents/researcher.py`
- **Node**: `researcher_node`
- **Model**: Gemini 2.0 Flash (Temperature 0)

## Tools
- **`src.skills.research`**: `search_web` (powered by Tavily API).

## Workflow
1.  Receive task from Supervisor (e.g., "Find latest LangGraph docs").
2.  Execute `search_web` with optimized queries.
3.  Synthesize findings into a concise summary.
4.  Return result message to Supervisor.
