from fastapi import APIRouter, Depends, HTTPException
from typing import List, Optional
from sqlmodel import Session, select
from ..database.database import get_session
from ..models.todo import Todo, TodoTagLink
from ..models.tag import Tag
from ..schemas.todo import TodoCreate, TodoRead, TodoUpdate, TodoReadMinimal
from ..schemas.tag import TagRead
from ..services.todo_service import TodoService

router = APIRouter()


@router.post("/", response_model=TodoRead)
def create_todo(
    todo: TodoCreate,
    session: Session = Depends(get_session)
) -> TodoRead:
    """
    Create a new todo item.
    """
    try:
        # Use the service to create the todo
        db_todo = TodoService.create_todo(session, todo)

        # Get tags for response
        tag_query = select(Tag).join(TodoTagLink).where(TodoTagLink.todo_id == db_todo.id)
        tags = session.exec(tag_query).all()

        # Create the response object
        todo_dict = db_todo.model_dump()
        todo_dict["tags"] = [TagRead.model_validate(tag) for tag in tags]

        return TodoRead.model_validate(todo_dict)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=dict)
def read_todos(
    skip: int = 0,
    limit: int = 20,
    status: Optional[str] = None,  # "completed", "pending", or "all"
    priority: Optional[str] = None,  # "Low", "Medium", "High"
    search: Optional[str] = None,  # Search term for title/description
    sort_by: Optional[str] = "created_at",  # "created_at", "updated_at", "priority", "due_date"
    sort_order: Optional[str] = "desc",  # "asc" or "desc"
    session: Session = Depends(get_session)
) -> dict:
    """
    Retrieve a list of todos with optional filtering and sorting.
    """
    # Use the service to get todos
    todos, total_count = TodoService.get_todos(
        session=session,
        skip=skip,
        limit=limit,
        status=status,
        priority=priority,
        search=search,
        sort_by=sort_by,
        sort_order=sort_order
    )

    # Convert to response model with tags
    result = []
    for todo in todos:
        # Get tags for this todo
        tag_query = select(Tag).join(TodoTagLink).where(TodoTagLink.todo_id == todo.id)
        tags = session.exec(tag_query).all()

        # Create the response object
        todo_dict = todo.model_dump()
        todo_dict["tags"] = [TagRead.model_validate(tag) for tag in tags]
        result.append(TodoReadMinimal.model_validate(todo_dict))

    # Calculate pagination info
    total_pages = (total_count + limit - 1) // limit
    current_page = (skip // limit) + 1

    return {
        "success": True,
        "data": {
            "todos": result,
            "pagination": {
                "page": current_page,
                "limit": limit,
                "total": total_count,
                "total_pages": total_pages,
                "has_next": current_page < total_pages,
                "has_prev": current_page > 1
            }
        }
    }


@router.get("/{todo_id}", response_model=TodoRead)
def read_todo(
    todo_id: int,
    session: Session = Depends(get_session)
) -> TodoRead:
    """
    Retrieve a specific todo by ID.
    """
    # Use the service to get the todo
    todo = TodoService.get_todo_by_id(session, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    # Get tags for this todo
    tag_query = select(Tag).join(TodoTagLink).where(TodoTagLink.todo_id == todo_id)
    tags = session.exec(tag_query).all()

    # Create the response object
    todo_dict = todo.model_dump()
    todo_dict["tags"] = [TagRead.model_validate(tag) for tag in tags]

    return TodoRead.model_validate(todo_dict)


@router.put("/{todo_id}", response_model=TodoRead)
def update_todo(
    todo_id: int,
    todo: TodoUpdate,
    session: Session = Depends(get_session)
) -> TodoRead:
    """
    Update an existing todo.
    """
    try:
        # Use the service to update the todo
        db_todo = TodoService.update_todo(session, todo_id, todo)
        if not db_todo:
            raise HTTPException(status_code=404, detail="Todo not found")

        # Get updated tags for response
        tag_query = select(Tag).join(TodoTagLink).where(TodoTagLink.todo_id == todo_id)
        tags = session.exec(tag_query).all()

        # Create the response object
        todo_dict = db_todo.model_dump()
        todo_dict["tags"] = [TagRead.model_validate(tag) for tag in tags]

        return TodoRead.model_validate(todo_dict)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{todo_id}")
def delete_todo(
    todo_id: int,
    session: Session = Depends(get_session)
) -> dict:
    """
    Delete a specific todo.
    """
    # Use the service to delete the todo
    success = TodoService.delete_todo(session, todo_id)
    if not success:
        raise HTTPException(status_code=404, detail="Todo not found")

    return {"message": "Todo deleted successfully"}


@router.patch("/{todo_id}/toggle", response_model=TodoRead)
def toggle_todo(
    todo_id: int,
    session: Session = Depends(get_session)
) -> TodoRead:
    """
    Toggle the completion status of a todo.
    """
    # Use the service to toggle the todo
    todo = TodoService.toggle_todo_completion(session, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    # Get tags for response
    tag_query = select(Tag).join(TodoTagLink).where(TodoTagLink.todo_id == todo_id)
    tags = session.exec(tag_query).all()

    # Create the response object
    todo_dict = todo.model_dump()
    todo_dict["tags"] = [TagRead.model_validate(tag) for tag in tags]

    return TodoRead.model_validate(todo_dict)