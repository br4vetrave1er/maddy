# System Architecture

## Overview
Maddy is a hierarchical deep agent system built using **LangGraph**, **FastAPI**, and **Docker**.

It employs a **Supervisor (Orchestrator)** pattern where a central LLM node routes tasks to specialized workers (`Coder`, `Researcher`) based on user intent. This allows for complex, multi-step reasoning and execution.

## Components

### 1. The Graph (Brain)
The core logic resides in `src/graph.py`, which defines a state machine:
- **State**: `AgentState` containing message history and `next` step.
- **Nodes**: `Supervisor`, `Coder`, `Researcher`.
- **Edges**: Conditional routing based on Supervisor's output.

### 2. Memory Layer
Checkpointed state persistence using `SqliteSaver` in `src/memory/storage.py`.
- Allows pausing/resuming conversations.
- Stores full execution trace for debugging.

### 3. Interface Layer
- **Rest API**: FastAPI server exposing endpoints for chat and streaming.
- **CLI**: Terminal interface for direct interaction.
- **Web UI**: Simple HTML/JS client consuming Server-Sent Events (SSE).

## Data Flow Diagram

```mermaid
graph TD
    User[User / Client] -->|POST /stream| API[FastAPI]
    API -->|Invoke| Graph[LangGraph App]
    
    subgraph Maddy System
        Graph -->|Load| DB[(SQLite Memory)]
        Graph -->|Route| Supervisor{Orchestrator}
        
        Supervisor -->|Delegate| Coder
        Supervisor -->|Delegate| Researcher
        
        Coder -->|Use| Git[Git Tools]
        Coder -->|Use| Editor[File Editor]
        
        Researcher -->|Use| Search[Tavily Search]
        
        Coder -->|Result| Supervisor
        Researcher -->|Result| Supervisor
        
        Supervisor -->|Finish| API
    end
    
    API -->|SSE Stream| User
```

## Sequence Diagram (Orchestration)

```mermaid
sequenceDiagram
    participant User
    participant Supervisor
    participant Coder
    participant Researcher
    
    User->>Supervisor: "Research LangGraph and write a summary"
    Supervisor->>Supervisor: Plan: Research -> Write
    Supervisor->>Researcher: "Research LangGraph"
    Researcher->>Supervisor: "Found docs at langchain.com..."
    Supervisor->>Coder: "Write summary.md with findings"
    Coder->>Supervisor: "File created."
    Supervisor->>User: "Done. Created summary.md"
```
