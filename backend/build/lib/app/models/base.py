from sqlmodel import SQLModel, Field


class TodoTagLink(SQLModel, table=True):
    __tablename__ = "todo_tag_link"

    todo_id: int = Field(foreign_key="todos.id", primary_key=True)
    tag_id: int = Field(foreign_key="tags.id", primary_key=True)