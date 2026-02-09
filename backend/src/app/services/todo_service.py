from sqlmodel import Session, select, case, func
from sqlalchemy.orm import selectinload
from typing import List, Optional
from ..models.todo import Todo, TodoTagLink
from ..models.tag import Tag
from ..schemas.todo import TodoCreate, TodoUpdate


class TodoService:
    """
    Service class for handling business logic related to Todo items.
    """

    @staticmethod
    def create_todo(session: Session, todo: TodoCreate, user_id: int) -> Todo:
        """
        Create a new todo item for a specific user.
        """
        # Create the todo object with user association
        db_todo = Todo(
            title=todo.title,
            description=todo.description,
            completed=todo.completed,
            priority=todo.priority,
            due_date=todo.due_date,
            user_id=user_id
        )

        # Add to session and commit
        session.add(db_todo)
        session.commit()
        session.refresh(db_todo)

        # If tags are specified, link them to the todo
        if todo.tag_ids:
            for tag_id in todo.tag_ids:
                # Verify the tag exists
                tag = session.get(Tag, tag_id)
                if not tag:
                    session.rollback()
                    raise ValueError(f"Tag with id {tag_id} not found")

                # Create the link
                link = TodoTagLink(todo_id=db_todo.id, tag_id=tag_id)
                session.add(link)

            session.commit()
            session.refresh(db_todo)

        return db_todo

    @staticmethod
    def get_todo_by_id(session: Session, todo_id: int, user_id: int) -> Optional[Todo]:
        """
        Retrieve a specific todo by ID for a specific user.
        """
        # Get the todo and ensure it belongs to the user
        # Don't load the tags relationship to avoid circular references
        statement = select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
        return session.exec(statement).first()

    @staticmethod
    def get_todos_with_tags(
        session: Session,
        user_id: int,
        skip: int = 0,
        limit: int = 20,
        status: Optional[str] = None,  # "completed", "pending", or "all"
        priority: Optional[str] = None,  # "Low", "Medium", "High"
        search: Optional[str] = None,  # Search term for title/description
        sort_by: Optional[str] = "created_at",  # "created_at", "updated_at", "priority", "due_date"
        sort_order: Optional[str] = "desc",  # "asc" or "desc"
    ) -> tuple[List, int]:  # Returns todos with tag IDs and total count
        """
        Retrieve a list of todos for a specific user with associated tag IDs, with optional filtering and sorting, with pagination info.
        """
        # Build the query for getting results
        query = select(Todo).where(Todo.user_id == user_id)

        # Apply filters to the query
        if status == "completed":
            query = query.where(Todo.completed == True)
        elif status == "pending":
            query = query.where(Todo.completed == False)

        if priority:
            query = query.where(Todo.priority == priority)

        if search:
            query = query.where(
                (Todo.title.contains(search)) |
                ((Todo.description.is_not(None)) & (Todo.description.contains(search)))
            )

        # Apply sorting
        if sort_by == "created_at":
            if sort_order == "asc":
                query = query.order_by(Todo.created_at)
            else:
                query = query.order_by(Todo.created_at.desc())
        elif sort_by == "updated_at":
            if sort_order == "asc":
                query = query.order_by(Todo.updated_at)
            else:
                query = query.order_by(Todo.updated_at.desc())
        elif sort_by == "priority":
            # Define custom ordering for priority: High > Medium > Low
            priority_order = case(
                (Todo.priority == "High", 1),
                (Todo.priority == "Medium", 2),
                (Todo.priority == "Low", 3),
                else_=4
            )
            if sort_order == "asc":
                query = query.order_by(priority_order)
            else:
                query = query.order_by(priority_order.desc())
        elif sort_by == "due_date":
            if sort_order == "asc":
                query = query.order_by(Todo.due_date)
            else:
                query = query.order_by(Todo.due_date.desc())

        # Apply pagination
        query = query.offset(skip).limit(limit)

        # Execute the query to get todos
        todos = session.exec(query).all()

        # Count total separately to avoid complex subquery
        count_query = select(func.count(Todo.id)).where(Todo.user_id == user_id)

        if status == "completed":
            count_query = count_query.where(Todo.completed == True)
        elif status == "pending":
            count_query = count_query.where(Todo.completed == False)

        if priority:
            count_query = count_query.where(Todo.priority == priority)

        if search:
            count_query = count_query.where(
                (Todo.title.contains(search)) |
                ((Todo.description.is_not(None)) & (Todo.description.contains(search)))
            )

        total_count = session.exec(count_query).one()

        # Construct response with tag IDs to avoid circular references
        # First, get all tag links for the todos in a single query
        if todos:
            todo_ids = [todo.id for todo in todos]
            tag_links_result = session.exec(
                select(TodoTagLink).where(TodoTagLink.todo_id.in_(todo_ids))
            ).all()

            # Create a mapping from todo_id to list of tag_ids
            todo_tag_map = {}
            for link in tag_links_result:
                if link.todo_id not in todo_tag_map:
                    todo_tag_map[link.todo_id] = []
                todo_tag_map[link.todo_id].append(link.tag_id)
        else:
            todo_tag_map = {}

        result = []
        for todo in todos:
            todo_dict = todo.model_dump()
            # Add tag IDs instead of full tag objects to avoid circular reference
            todo_dict["tag_ids"] = todo_tag_map.get(todo.id, [])
            # Remove the full tags object to prevent circular reference
            if "tags" in todo_dict:
                del todo_dict["tags"]
            result.append(todo_dict)

        return result, total_count

    @staticmethod
    def get_todos(
        session: Session,
        user_id: int,
        skip: int = 0,
        limit: int = 20,
        status: Optional[str] = None,  # "completed", "pending", or "all"
        priority: Optional[str] = None,  # "Low", "Medium", "High"
        search: Optional[str] = None,  # Search term for title/description
        sort_by: Optional[str] = "created_at",  # "created_at", "updated_at", "priority", "due_date"
        sort_order: Optional[str] = "desc",  # "asc" or "desc"
    ) -> tuple[List[Todo], int]:  # Returns todos and total count
        """
        Retrieve a list of todos for a specific user with optional filtering and sorting, with pagination info.
        """
        # Build the query for getting results
        query = select(Todo).where(Todo.user_id == user_id)

        # Apply filters to the query
        if status == "completed":
            query = query.where(Todo.completed == True)
        elif status == "pending":
            query = query.where(Todo.completed == False)

        if priority:
            query = query.where(Todo.priority == priority)

        if search:
            query = query.where(
                (Todo.title.contains(search)) |
                ((Todo.description.is_not(None)) & (Todo.description.contains(search)))
            )

        # Apply sorting
        if sort_by == "created_at":
            if sort_order == "asc":
                query = query.order_by(Todo.created_at)
            else:
                query = query.order_by(Todo.created_at.desc())
        elif sort_by == "updated_at":
            if sort_order == "asc":
                query = query.order_by(Todo.updated_at)
            else:
                query = query.order_by(Todo.updated_at.desc())
        elif sort_by == "priority":
            # Define custom ordering for priority: High > Medium > Low
            priority_order = case(
                (Todo.priority == "High", 1),
                (Todo.priority == "Medium", 2),
                (Todo.priority == "Low", 3),
                else_=4
            )
            if sort_order == "asc":
                query = query.order_by(priority_order)
            else:
                query = query.order_by(priority_order.desc())
        elif sort_by == "due_date":
            if sort_order == "asc":
                query = query.order_by(Todo.due_date)
            else:
                query = query.order_by(Todo.due_date.desc())

        # Apply pagination
        query = query.offset(skip).limit(limit)

        # Execute the query to get todos
        todos = session.exec(query).all()

        # Count total separately to avoid complex subquery
        count_query = select(func.count(Todo.id)).where(Todo.user_id == user_id)

        if status == "completed":
            count_query = count_query.where(Todo.completed == True)
        elif status == "pending":
            count_query = count_query.where(Todo.completed == False)

        if priority:
            count_query = count_query.where(Todo.priority == priority)

        if search:
            count_query = count_query.where(
                (Todo.title.contains(search)) |
                ((Todo.description.is_not(None)) & (Todo.description.contains(search)))
            )

        total_count = session.exec(count_query).one()

        return todos, total_count

    @staticmethod
    def update_todo(session: Session, todo_id: int, todo_update: TodoUpdate, user_id: int) -> Optional[Todo]:
        """
        Update an existing todo for a specific user.
        """
        # Get the existing todo and ensure it belongs to the user
        statement = select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
        db_todo = session.exec(statement).first()

        if not db_todo:
            return None

        # Update the fields that were provided
        update_data = todo_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_todo, field, value)

        # Handle tag updates if provided
        if todo_update.tag_ids is not None:
            # Remove existing links
            existing_links = session.exec(
                select(TodoTagLink).where(TodoTagLink.todo_id == todo_id)
            ).all()
            for link in existing_links:
                session.delete(link)

            # Add new links
            for tag_id in todo_update.tag_ids:
                # Verify the tag exists
                tag = session.get(Tag, tag_id)
                if not tag:
                    session.rollback()
                    raise ValueError(f"Tag with id {tag_id} not found")

                # Create the link
                link = TodoTagLink(todo_id=todo_id, tag_id=tag_id)
                session.add(link)

        session.add(db_todo)
        session.commit()
        session.refresh(db_todo)

        return db_todo

    @staticmethod
    def delete_todo(session: Session, todo_id: int, user_id: int) -> bool:
        """
        Delete a specific todo for a specific user.
        """
        # Get the todo and ensure it belongs to the user
        statement = select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
        todo = session.exec(statement).first()

        if not todo:
            return False

        # Remove any tag links first
        links = session.exec(
            select(TodoTagLink).where(TodoTagLink.todo_id == todo_id)
        ).all()
        for link in links:
            session.delete(link)

        # Delete the todo
        session.delete(todo)
        session.commit()

        return True

    @staticmethod
    def toggle_todo_completion(session: Session, todo_id: int, user_id: int) -> Optional[Todo]:
        """
        Toggle the completion status of a todo for a specific user.
        """
        # Get the todo and ensure it belongs to the user
        statement = select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
        todo = session.exec(statement).first()

        if not todo:
            return None

        # Toggle the completion status
        todo.completed = not todo.completed
        session.add(todo)
        session.commit()
        session.refresh(todo)

        return todo