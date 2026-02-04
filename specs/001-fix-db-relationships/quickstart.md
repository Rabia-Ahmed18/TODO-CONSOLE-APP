# Quickstart Guide: Fix Database Relationships for Todo-Tag Many-to-Many Association

## Overview
This guide provides step-by-step instructions to resolve the database relationship issues causing the "Failed to Fetch" error in the TodoForm. The main issue is circular references in the Todo-Tag many-to-many relationship that cause serialization loops and query deadlocks.

## Prerequisites
- Python 3.12+ installed
- Node.js 18+ installed (for frontend)
- Access to the project repository
- Backup of the current database (todo_app.db)

## Step-by-Step Implementation

### Step 1: Update Data Models
1. Navigate to `src/app/models/todo.py`
2. Update the Todo model to use a custom serializer that excludes the tags relationship during JSON serialization:
   ```python
   class Todo(TodoBase, table=True):
       __tablename__ = "todos"

       id: Optional[int] = Field(default=None, primary_key=True)
       created_at: datetime = Field(default_factory=datetime.utcnow)
       updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})

       # Relationship to user who owns the todo
       user_id: int = Field(foreign_key="users.id")
       user: "User" = Relationship(back_populates="todos")

       # Relationship to tags through the link table
       # Using lazy loading to avoid circular reference issues
       tags: List["Tag"] = Relationship(
           back_populates="todos", 
           link_model=TodoTagLink,
           sa_relationship_kwargs={"lazy": "select"}
       )
   ```

3. Navigate to `src/app/models/tag.py`
4. Update the Tag model similarly:
   ```python
   class Tag(TagBase, table=True):
       __tablename__ = "tags"

       id: Optional[int] = Field(default=None, primary_key=True)
       created_at: datetime = Field(default_factory=datetime.utcnow)

       # Relationship to todos through the link table
       # Using lazy loading to avoid circular reference issues
       todos: List["Todo"] = Relationship(
           back_populates="tags", 
           link_model=TodoTagLink,
           sa_relationship_kwargs={"lazy": "select"}
       )
   ```

### Step 2: Create Separate API Schemas
1. Create new Pydantic schemas that don't include circular references
2. In `src/app/schemas/todo.py`, create separate schemas:
   ```python
   # Schema for reading a Todo with minimal tag information
   class TodoReadMinimal(TodoBase):
       id: int
       user_id: int
       created_at: datetime
       updated_at: datetime
       # Include only tag IDs to avoid circular reference
       tag_ids: List[int] = []
   ```

3. In `src/app/schemas/tag.py`, ensure clean separation:
   ```python
   # Schema for reading a Tag
   class TagRead(TagBase):
       id: int
       created_at: datetime
       # Exclude the todos field to prevent circular reference
   ```

### Step 3: Update Service Layer
1. In `src/app/services/todo_service.py`, update the get_todos method to use selectinload for efficient tag loading:
   ```python
   from sqlalchemy.orm import selectinload
   
   @staticmethod
   def get_todos_with_tags(session: Session, user_id: int, skip: int = 0, limit: int = 20):
       # Use selectinload to efficiently load tags without circular references
       query = select(Todo).where(Todo.user_id == user_id).options(selectinload(Todo.tags))
       # Apply pagination
       query = query.offset(skip).limit(limit)
       todos = session.exec(query).all()
       
       # Manually construct response to avoid circular serialization
       result = []
       for todo in todos:
           todo_dict = todo.model_dump()
           # Add tag IDs instead of full tag objects
           todo_dict["tag_ids"] = [tag.id for tag in todo.tags]
           # Remove the full tags object to prevent circular reference
           del todo_dict["tags"]
           result.append(TodoReadMinimal.model_validate(todo_dict))
       
       # Also get total count
       count_query = select(func.count(Todo.id)).where(Todo.user_id == user_id)
       total_count = session.exec(count_query).one()
       
       return result, total_count
   ```

### Step 4: Update API Endpoints
1. In `src/app/api/v1/endpoints/todos.py`, update the read_todos endpoint:
   ```python
   @router.get("/", response_model=Dict)
   def read_todos(
       skip: int = 0,
       limit: int = 20,
       current_user: User = Depends(get_current_active_user),
       session: Session = Depends(get_session)
   ) -> Dict:
       """
       Retrieve a list of todos for the current user.
       """
       # Use the service method that handles relationships properly
       todos, total_count = TodoService.get_todos_with_tags(
           session=session,
           user_id=current_user.id,
           skip=skip,
           limit=limit
       )
       
       # Calculate pagination info
       total_pages = (total_count + limit - 1) // limit
       current_page = (skip // limit) + 1
       
       return {
           "success": True,
           "data": {
               "todos": todos,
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
   ```

### Step 5: Update Tags Endpoint
1. In `src/app/api/v1/endpoints/tags.py`, ensure the response doesn't include todos:
   ```python
   @router.get("/", response_model=Dict)
   def read_tags(
       skip: int = 0,
       limit: int = 20,
       current_user: User = Depends(get_current_active_user),
       session: Session = Depends(get_session)
   ) -> Dict:
       """
       Retrieve a list of tags for the current user.
       """
       # Build query for tags
       query = select(Tag).order_by(Tag.created_at.desc())
       
       # Apply pagination
       query = query.offset(skip).limit(limit)
       tags = session.exec(query).all()
       
       # Convert to response model (ensure no circular reference)
       tag_responses = [TagRead.from_orm(tag) for tag in tags]
       
       # Get total count
       count_query = select(func.count(Tag.id))
       total_count = session.exec(count_query).one()
       
       return {
           "success": True,
           "data": {
               "tags": tag_responses,
               "pagination": {
                   "total": total_count
               }
           }
       }
   ```

### Step 6: Test the Changes
1. Start the backend server: `python -m uvicorn src.app.main:app --reload`
2. Test the tags endpoint: `curl -X GET http://localhost:8000/api/v1/tags -H "Authorization: Bearer <valid_token>"`
3. Test the todos endpoint: `curl -X GET http://localhost:8000/api/v1/todos -H "Authorization: Bearer <valid_token>"`
4. Verify that both endpoints return responses within 1-2 seconds without hanging

### Step 7: Update Frontend (if needed)
1. Verify that the TodoForm component can now successfully fetch tags
2. Update the frontend API calls if the response format has changed

## Verification
- [ ] Tags endpoint responds with 200 OK status consistently
- [ ] Todos endpoint responds with 200 OK status consistently
- [ ] No database query hangs or timeouts occur during normal operations
- [ ] Frontend TodoForm can successfully fetch tags without timeouts
- [ ] Users can retrieve todos with associated tags within 2 seconds