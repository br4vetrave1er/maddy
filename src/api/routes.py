from fastapi import APIRouter
from pydantic import BaseModel
from src.graph import graph
from langchain_core.messages import HumanMessage
import json

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    thread_id: str = "1"

@router.get("/threads")
def get_threads():
    # We need to access the memory manager instance used by graph
    # In src/graph.py, 'memory' is instantiated globally.
    # We should probably export it or create a singleton.
    # For now, let's import it from src.graph
    from src.graph import memory
    return {"threads": memory.list_threads()}

from fastapi.responses import StreamingResponse

@router.post("/stream")
async def stream_chat(request: ChatRequest):
    config = {"configurable": {"thread_id": request.thread_id}}
    inputs = {"messages": [HumanMessage(content=request.message)]}
    
    async def event_generator():
        # Use graph.stream (sync) instead of astream because SqliteSaver is sync.
        # FastAPI runs sync iterators in a thread pool.
        for event in graph.stream(inputs, config=config):
            # event is a dict of node names to state updates
            # We want to yield new messages
            for node, values in event.items():
                if "messages" in values:
                    last_msg = values["messages"][-1]
                    # Yield as SSE event
                    yield f"data: {json.dumps({'node': node, 'content': last_msg.content})}\n\n"
                elif "next" in values:
                    # Yield routing info
                    content = f"Routing to: {values['next']}"
                    yield f"data: {json.dumps({'node': node, 'content': content})}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")

@router.post("/chat")
async def chat(request: ChatRequest):
    config = {"configurable": {"thread_id": request.thread_id}}
    inputs = {"messages": [HumanMessage(content=request.message)]}
    
    # Run the graph
    result = graph.invoke(inputs, config=config)
    
    # Get last message
    last_msg = result["messages"][-1]
    return {"response": last_msg.content}
