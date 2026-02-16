# API Documentation

## Base URL
`http://localhost:1055`

## Endpoints

### 1. Chat Completion
**POST** `/chat`

Simple synchronous chat. Returns the final response after the agent finishes.

**Request**:
```json
{
  "message": "Hello",
  "thread_id": "1"
}
```

**Response**:
```json
{
  "response": "Hello! How can I help you today?"
}
```

---

### 2. Streaming Chat
**POST** `/stream`

Server-Sent Events (SSE) stream providing real-time updates on agent reasoning.

**Request**:
```json
{
  "message": "Research Python",
  "thread_id": "2" // Different thread
}
```

**Events**:
- `Routing`: `data: {"node": "Supervisor", "content": "Routing to: Researcher"}`
- `Content`: `data: {"node": "Researcher", "content": "I found information on Python..."}`
- `Done`: `data: [DONE]`

---

### 3. List Threads
**GET** `/threads`

Returns a list of active conversation IDs.

**Response**:
```json
{
  "threads": ["1", "2"]
}
```
