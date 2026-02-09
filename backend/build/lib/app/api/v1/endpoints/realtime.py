from typing import Dict, List
import asyncio
import json
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlmodel import Session
from app.database.database import get_session
from app.models.todo import Todo
from app.schemas.todo import TodoRead

router = APIRouter()

# Store active connections
active_connections: List[Dict] = []

@router.get("/events")
async def stream_events():
    """
    Stream real-time updates to connected clients using Server-Sent Events
    """
    async def event_generator():
        # Register this connection
        queue = asyncio.Queue()
        active_connections.append(queue)
        
        try:
            while True:
                # Wait for an event from the queue
                event_data = await queue.get()
                
                # Send the event to the client
                yield f"data: {json.dumps(event_data)}\n\n"
        except asyncio.CancelledError:
            # Connection closed by client
            active_connections.remove(queue)
            raise
    
    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "Access-Control-Allow-Origin": "*",
        }
    )

def broadcast_event(event_type: str, data: dict):
    """
    Broadcast an event to all connected clients
    """
    event_data = {
        "event": event_type,
        "data": data,
        "timestamp": asyncio.get_event_loop().time()
    }
    
    # Send to all active connections
    for queue in active_connections[:]:  # Copy list to avoid modification during iteration
        try:
            queue.put_nowait(event_data)
        except asyncio.QueueFull:
            # If queue is full, remove the connection
            if queue in active_connections:
                active_connections.remove(queue)

# Endpoint to trigger a test event
@router.post("/broadcast-test")
async def broadcast_test_event(todo_id: int):
    """
    Test endpoint to broadcast a sample event
    """
    # Get the todo from the database
    db: Session = next(get_session())
    todo = db.get(Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    # Broadcast the event
    broadcast_event("todo_updated", TodoRead.model_validate(todo).model_dump())
    
    return {"message": f"Test event broadcast for todo {todo_id}"}

# Add event broadcasting to existing todo operations
def notify_todo_created(todo: Todo):
    broadcast_event("todo_created", TodoRead.model_validate(todo).model_dump())

def notify_todo_updated(todo: Todo):
    broadcast_event("todo_updated", TodoRead.model_validate(todo).model_dump())

def notify_todo_deleted(todo_id: int):
    broadcast_event("todo_deleted", {"id": todo_id})