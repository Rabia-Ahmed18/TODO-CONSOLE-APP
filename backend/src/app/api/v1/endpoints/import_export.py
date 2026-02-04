from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from fastapi.responses import StreamingResponse
from typing import List
import json
import csv
from io import StringIO
from sqlmodel import Session, select
from datetime import datetime
from app.database.database import get_session
from app.models.todo import Todo
from app.models.user import User
from app.schemas.todo import TodoRead
from app.services.todo_service import TodoService
from app.core.auth import get_current_active_user

router = APIRouter()


@router.get("/export/json")
async def export_todos_json(current_user: User = Depends(get_current_active_user), session: Session = Depends(get_session)):
    """
    Export all todos for the current user as JSON
    """
    # Get all todos for the current user
    todos, _ = TodoService.get_todos(session=session, user_id=current_user.id)
    
    # Convert todos to dictionaries
    todos_data = []
    for todo in todos:
        # Get tags for this todo
        todo_dict = todo.model_dump()
        todos_data.append(todo_dict)
    
    # Create JSON response
    json_content = json.dumps(todos_data, indent=2, default=str)
    
    # Create a streaming response
    def generate():
        yield json_content
    
    return StreamingResponse(generate(), media_type="application/json", headers={
        "Content-Disposition": f"attachment; filename=todos_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    })


@router.get("/export/csv")
async def export_todos_csv(current_user: User = Depends(get_current_active_user), session: Session = Depends(get_session)):
    """
    Export all todos for the current user as CSV
    """
    # Get all todos for the current user
    todos, _ = TodoService.get_todos(session=session, user_id=current_user.id)
    
    # Prepare CSV data
    output = StringIO()
    writer = None
    
    for i, todo in enumerate(todos):
        todo_dict = todo.model_dump()
        
        # Write header row only once
        if i == 0:
            writer = csv.DictWriter(output, fieldnames=todo_dict.keys())
            writer.writeheader()
        
        # Write the todo data
        writer.writerow(todo_dict)
    
    # Get CSV content
    csv_content = output.getvalue()
    output.close()
    
    # Create a streaming response
    def generate():
        yield csv_content
    
    return StreamingResponse(generate(), media_type="text/csv", headers={
        "Content-Disposition": f"attachment; filename=todos_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    })


@router.post("/import/json")
async def import_todos_json(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Import todos from a JSON file
    """
    if not file.filename.endswith('.json'):
        raise HTTPException(status_code=400, detail="File must be a JSON file")
    
    # Read the file content
    content = await file.read()
    try:
        todos_data = json.loads(content.decode('utf-8'))
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid JSON format")
    
    # Import each todo
    imported_count = 0
    for todo_data in todos_data:
        try:
            # Create a TodoCreate object from the data
            from ...schemas.todo import TodoCreate
            todo_create = TodoCreate(**{k: v for k, v in todo_data.items() if k in TodoCreate.__annotations__})
            
            # Create the todo using the service
            TodoService.create_todo(session, todo_create, current_user.id)
            imported_count += 1
        except Exception as e:
            # Log the error but continue with other todos
            print(f"Error importing todo: {str(e)}")
            continue
    
    return {
        "success": True,
        "message": f"Successfully imported {imported_count} todos from JSON file"
    }


@router.post("/import/csv")
async def import_todos_csv(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Import todos from a CSV file
    """
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be a CSV file")
    
    # Read the file content
    content = await file.read()
    content_str = content.decode('utf-8')
    
    # Parse CSV
    csv_reader = csv.DictReader(StringIO(content_str))
    todos_data = [row for row in csv_reader]
    
    # Import each todo
    imported_count = 0
    for todo_data in todos_data:
        try:
            # Create a TodoCreate object from the data
            from ...schemas.todo import TodoCreate
            # Filter out fields that aren't in TodoCreate
            filtered_data = {k: v for k, v in todo_data.items() if k in TodoCreate.__annotations__}
            todo_create = TodoCreate(**filtered_data)
            
            # Create the todo using the service
            TodoService.create_todo(session, todo_create, current_user.id)
            imported_count += 1
        except Exception as e:
            # Log the error but continue with other todos
            print(f"Error importing todo: {str(e)}")
            continue
    
    return {
        "success": True,
        "message": f"Successfully imported {imported_count} todos from CSV file"
    }