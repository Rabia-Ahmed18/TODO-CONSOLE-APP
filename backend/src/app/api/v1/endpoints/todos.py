from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Optional
from sqlmodel import Session, select
from app.database.database import get_session
from app.models.todo import Todo, TodoTagLink
from app.models.tag import Tag
from app.models.user import User
from app.schemas.todo import TodoCreate, TodoRead, TodoUpdate, TodoReadMinimal
from app.schemas.tag import TagRead
from app.services.todo_service import TodoService
from app.core.auth import get_current_active_user
from .realtime import notify_todo_created, notify_todo_updated, notify_todo_deleted

router = APIRouter()


@router.post("/", response_model=dict)
def create_todo(
    todo: TodoCreate,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
) -> dict:
    """
    Create a new todo item for the current user.
    """
    try:
        # Use the service to create the todo
        db_todo = TodoService.create_todo(session, todo, current_user.id)

        # Use the service to get the todo with tag IDs to avoid circular reference
        todo_with_tags = TodoService.get_todo_by_id(session, db_todo.id, current_user.id)

        # Create the response object without the full tags relationship to avoid circular reference
        todo_dict = todo_with_tags.model_dump()
        # Add tag IDs instead of full tag objects to avoid circular reference
        # Get tag IDs through a separate query to avoid loading the full relationship
        tag_query = select(TodoTagLink).where(TodoTagLink.todo_id == db_todo.id)
        tag_links = session.exec(tag_query).all()
        todo_dict["tag_ids"] = [link.tag_id for link in tag_links]
        # Remove the full tags object to prevent circular reference
        if "tags" in todo_dict:
            del todo_dict["tags"]

        # Notify clients of the new todo
        notify_todo_created(db_todo)

        return {
            "success": True,
            "data": {
                "todo": TodoRead.model_validate(todo_dict)
            }
        }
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
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
) -> dict:
    """
    Retrieve a list of todos for the current user with optional filtering and sorting.
    """
    # Use the service to get todos with tag IDs to avoid circular references
    todos_data, total_count = TodoService.get_todos_with_tags(
        session=session,
        user_id=current_user.id,
        skip=skip,
        limit=limit,
        status=status,
        priority=priority,
        search=search,
        sort_by=sort_by,
        sort_order=sort_order
    )

    # Convert the raw data to the appropriate response format
    todos_list = []
    for todo_dict in todos_data:
        # Create TodoReadMinimal objects from the dictionaries
        todo_read_minimal = TodoReadMinimal(**todo_dict)
        todos_list.append(todo_read_minimal)

    # Calculate pagination info
    total_pages = (total_count + limit - 1) // limit
    current_page = (skip // limit) + 1

    return {
        "success": True,
        "data": {
            "todos": todos_list,
            "pagination": {
                "page": current_page,
                "limit": limit,
                "total": total_count,
                "total_pages": total_count // limit + (1 if total_count % limit != 0 else 0),
                "has_next": current_page < (total_count // limit + (1 if total_count % limit != 0 else 0)),
                "has_prev": current_page > 1
            }
        }
    }


@router.get("/{todo_id}", response_model=dict)
def read_todo(
    todo_id: int,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
) -> dict:
    """
    Retrieve a specific todo by ID for the current user.
    """
    # Use the service to get the todo with tag IDs to avoid circular reference
    todo = TodoService.get_todo_by_id(session, todo_id, current_user.id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    # Create the response object without the full tags relationship to avoid circular reference
    todo_dict = todo.model_dump()
    # Add tag IDs instead of full tag objects to avoid circular reference
    # Get tag IDs through a separate query to avoid loading the full relationship
    tag_query = select(TodoTagLink).where(TodoTagLink.todo_id == todo_id)
    tag_links = session.exec(tag_query).all()
    todo_dict["tag_ids"] = [link.tag_id for link in tag_links]
    # Remove the full tags object to prevent circular reference
    if "tags" in todo_dict:
        del todo_dict["tags"]

    return {
        "success": True,
        "data": {
            "todo": TodoRead.model_validate(todo_dict)
        }
    }


@router.put("/{todo_id}", response_model=dict)
def update_todo(
    todo_id: int,
    todo: TodoUpdate,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
) -> dict:
    """
    Update an existing todo for the current user.
    """
    try:
        # Use the service to update the todo
        db_todo = TodoService.update_todo(session, todo_id, todo, current_user.id)
        if not db_todo:
            raise HTTPException(status_code=404, detail="Todo not found")

        # Create the response object without the full tags relationship to avoid circular reference
        todo_dict = db_todo.model_dump()
        # Add tag IDs instead of full tag objects to avoid circular reference
        # Get tag IDs through a separate query to avoid loading the full relationship
        tag_query = select(TodoTagLink).where(TodoTagLink.todo_id == todo_id)
        tag_links = session.exec(tag_query).all()
        todo_dict["tag_ids"] = [link.tag_id for link in tag_links]
        # Remove the full tags object to prevent circular reference
        if "tags" in todo_dict:
            del todo_dict["tags"]

        # Notify clients of the updated todo
        notify_todo_updated(db_todo)

        return {
            "success": True,
            "data": {
                "todo": TodoRead.model_validate(todo_dict)
            }
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{todo_id}")
def delete_todo(
    todo_id: int,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
) -> dict:
    """
    Delete a specific todo for the current user.
    """
    # Use the service to delete the todo
    success = TodoService.delete_todo(session, todo_id, current_user.id)
    if not success:
        raise HTTPException(status_code=404, detail="Todo not found")

    # Notify clients of the deleted todo
    notify_todo_deleted(todo_id)

    return {
        "success": True,
        "message": "Todo deleted successfully"
    }


@router.patch("/{todo_id}/toggle-complete", response_model=dict)
def toggle_todo(
    todo_id: int,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
) -> dict:
    """
    Toggle the completion status of a todo for the current user.
    """
    # Use the service to toggle the todo
    todo = TodoService.toggle_todo_completion(session, todo_id, current_user.id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    # Create the response object without the full tags relationship to avoid circular reference
    todo_dict = todo.model_dump()
    # Add tag IDs instead of full tag objects to avoid circular reference
    # Get tag IDs through a separate query to avoid loading the full relationship
    tag_query = select(TodoTagLink).where(TodoTagLink.todo_id == todo_id)
    tag_links = session.exec(tag_query).all()
    todo_dict["tag_ids"] = [link.tag_id for link in tag_links]
    # Remove the full tags object to prevent circular reference
    if "tags" in todo_dict:
        del todo_dict["tags"]

    # Notify clients of the updated todo
    notify_todo_updated(todo)

    return {
        "success": True,
        "data": {
            "todo": TodoRead.model_validate(todo_dict)
        }
    }