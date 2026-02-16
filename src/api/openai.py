from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from typing import List, Optional, Literal, Dict, Any
import json
import time
import uuid
import aiosqlite
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from langchain_core.messages import HumanMessage
from src.graph import builder

router = APIRouter()

# OpenAI-compatible models
class ChatMessage(BaseModel):
    role: str
    content: str

class ChatCompletionRequest(BaseModel):
    model: str = "maddy"
    messages: List[ChatMessage]
    stream: bool = False

# We only implement streaming for now as required by Open WebUI (mostly)
# but we can do non-stream too if needed. For now, let's assume stream=True or False.

@router.get("/v1/models")
async def list_models():
    return {
        "object": "list",
        "data": [
            {
                "id": "maddy",
                "object": "model",
                "created": int(time.time()),
                "owned_by": "maddy",
            }
        ]
    }

async def stream_generator(inputs, config):
    async with aiosqlite.connect("maddy_memory.sqlite", check_same_thread=False) as conn:
        memory = AsyncSqliteSaver(conn)
        graph = builder.compile(checkpointer=memory)
        
        chat_id = f"chatcmpl-{uuid.uuid4()}"
        created = int(time.time())
        
        try:
            async for event in graph.astream_events(inputs, config=config, version="v2"):
                kind = event["event"]
                
                if kind == "on_chat_model_stream":
                    content = event["data"]["chunk"].content
                    if content:
                        # Extract node name from metadata
                        metadata = event.get("metadata", {})
                        node = metadata.get("langgraph_node", "")
                        
                        # Only stream tokens from Supervisor for the main response
                        if node == "Supervisor":
                            chunk = {
                                "id": chat_id,
                                "object": "chat.completion.chunk",
                                "created": created,
                                "model": "maddy",
                                "choices": [
                                    {
                                        "index": 0,
                                        "delta": {"content": content},
                                        "finish_reason": None
                                    }
                                ]
                            }
                            yield f"data: {json.dumps(chunk)}\n\n"
                            
                elif kind == "on_chain_end":
                     # Optional: could inject "thought" events if OpenWebUI supports them, 
                     # or just log them. For now, we stick to standard text streaming.
                    pass

            # End stream
            chunk = {
                "id": chat_id,
                "object": "chat.completion.chunk",
                "created": created,
                "model": "maddy",
                "choices": [
                    {
                        "index": 0,
                        "delta": {},
                        "finish_reason": "stop"
                    }
                ]
            }
            yield f"data: {json.dumps(chunk)}\n\n"
            yield "data: [DONE]\n\n"
            
        except Exception as e:
            # In streaming, we can't easily return a 500 once started, 
            # but we can try to yield an error or just stop.
            print(f"Error in stream: {e}")
            yield f"data: {json.dumps({'error': str(e)})}\n\n"

@router.post("/v1/chat/completions")
async def chat_completions(request: Request, body: ChatCompletionRequest):
    # Use a fixed thread_id for now, or derive from user (Open WebUI sends 'user' field in body?)
    # For now, simplistic session management.
    # OpenWebUI usually expects a stateful back-and-forth if we return history?
    # Actually, OpenWebUI sends the full history every time in 'messages'.
    # So we should probably just take the LAST message as the new input,
    # and rely on our internal memory? 
    # OR, we should rely on OpenWebUI's history and not use our internal memory?
    # Maddy is stateful. If OpenWebUI sends full history, we might duplicate attributes if we pass all to Maddy.
    # BEST APPROACH for LangGraph + External UI:
    # 1. Take ONLY the last message from Open WebUI.
    # 2. Pass it to Maddy. Maddy has its own memory (SqliteSaver).
    # 3. We need a way to map Open WebUI sessions/threads to Maddy threads.
    # Open WebUI sends authorization header? Or maybe we just use a single thread for "maddy" model?
    # Let's check headers for x-user-id or similar? 
    # For simplicity v1: Use a static thread_id "1" (User requested minimal changes).
    
    last_message = body.messages[-1].content
    inputs = {"messages": [HumanMessage(content=last_message)]}
    config = {"configurable": {"thread_id": "1"}}

    if body.stream:
        return StreamingResponse(
            stream_generator(inputs, config),
            media_type="text/event-stream"
        )
    else:
        # Non-streaming fallback
        # Just collect the response (simple impl for now)
        full_content = ""
        async with aiosqlite.connect("maddy_memory.sqlite", check_same_thread=False) as conn:
            memory = AsyncSqliteSaver(conn)
            graph = builder.compile(checkpointer=memory)
            
            async for event in graph.astream(inputs, config=config):
                for node, values in event.items():
                    if node == "Supervisor" and "messages" in values:
                         full_content += values["messages"][-1].content
        
        return {
            "id": f"chatcmpl-{uuid.uuid4()}",
            "object": "chat.completion",
            "created": int(time.time()),
            "model": "maddy",
            "choices": [{
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": full_content,
                },
                "finish_reason": "stop"
            }]
        }
