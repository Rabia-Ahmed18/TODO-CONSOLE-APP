from sqlmodel import Session, select
from typing import List
from ..models.tag import Tag
from ..schemas.tag import TagCreate


class TagService:
    """
    Service class for handling business logic related to Tag items.
    """
    
    @staticmethod
    def create_tag(session: Session, tag: TagCreate) -> Tag:
        """
        Create a new tag.
        """
        # Check if tag with this name already exists
        existing_tag = session.exec(select(Tag).where(Tag.name == tag.name)).first()
        if existing_tag:
            raise ValueError("Tag with this name already exists")
        
        # Create the tag object
        db_tag = Tag(name=tag.name)
        
        # Add to session and commit
        session.add(db_tag)
        session.commit()
        session.refresh(db_tag)
        
        return db_tag

    @staticmethod
    def get_tag_by_id(session: Session, tag_id: int) -> Tag:
        """
        Retrieve a specific tag by ID.
        """
        return session.get(Tag, tag_id)

    @staticmethod
    def get_tags(session: Session, skip: int = 0, limit: int = 20) -> List[Tag]:
        """
        Retrieve a list of tags.
        """
        # Build the query
        query = select(Tag).offset(skip).limit(limit)
        
        # Execute the query
        return session.exec(query).all()