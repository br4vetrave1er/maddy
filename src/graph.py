from langgraph.graph import StateGraph, END
from src.state import AgentState
from src.agents.orchestrator import supervisor_node
from src.agents.coder import coder_node
from src.agents.researcher import researcher_node
from src.memory.storage import MemoryManager

# Create Memory
memory = MemoryManager()

# Create Graph
builder = StateGraph(AgentState)

# Add Nodes
builder.add_node("Supervisor", supervisor_node)
builder.add_node("Coder", coder_node)
builder.add_node("Researcher", researcher_node)

# Add Edges
builder.add_edge("Coder", "Supervisor")
builder.add_edge("Researcher", "Supervisor")

# Conditional Routing
builder.add_conditional_edges(
    "Supervisor",
    lambda x: x["next"],
    {
        "Coder": "Coder",
        "Researcher": "Researcher",
        "FINISH": END
    }
)

builder.set_entry_point("Supervisor")

# Compile with Memory
graph = builder.compile(checkpointer=memory.get_checkpointer())
