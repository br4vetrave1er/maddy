# Application Configuration & Lifecycle

Maddy is a FastAPI application that orchestrates a LangGraph agent.

## Entry Points

### 1. Web API Server (`src/api/server.py`)
- **Port**: 1055
- **Framework**: FastAPI
- **Purpose**: Serves HTTP endpoints (`/chat`, `/stream`) and the static Web UI.
- **Run Locally**:
    ```bash
    python src/api/server.py
    ```

### 2. CLI Tool (`src/cli.py`)
- **Framework**: Typer
- **Purpose**: Interactive terminal chat and task management.
- **Commands**:
    - `repl`: Start interactive chat.
    - `chat --message "..."`: Send a single message.
    - `list-tasks`: View active threads.

## Configuration

### `src/state.py`
Defines the `AgentState` schema used throughout the graph.
- `messages`: List of LangChain messages.
- `next`: The next node to execute.

### `src/agents/prompts/`
Contains the system prompts for each agent personality.
- `orchestrator.py`: Supervisor instructions.
- `coder.py`: Coder instructions.
- `researcher.py`: Researcher instructions.

## Dependency Management
- **`pyproject.toml`**: Configuration for build tools and linters (`ruff`, `mypy`).
- **`requirements.txt`**: Python dependencies installed in the Docker container.
