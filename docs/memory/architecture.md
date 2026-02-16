# Memory Architecture

Maddy uses a persistent memory layer to maintain conversation state across user interactions and server restarts.

## Implementation
- **File**: `src/memory/storage.py`
- **Class**: `MemoryManager`
- **Backend**: `langgraph.checkpoint.sqlite.SqliteSaver`

## Schema
Data is stored in `maddy_memory.sqlite`.
The database stores simpler pickles of the graph state:

| Field | Description |
|---|---|
| `thread_id` | Unique identifier for a conversation. |
| `checkpoint_id` | Version of the state (incremented on each step). |
| `checkpoint` | Serialized state (messages, active node). |
| `metadata` | Timestamp, etc. |

## Usage
The memory manager is injected into the graph compilation step:

```python
memory = MemoryManager()
graph = builder.compile(checkpointer=memory.get_checkpointer())
```

This allows the API to resume a specific thread by passing `{"configurable": {"thread_id": "..."}}`.
