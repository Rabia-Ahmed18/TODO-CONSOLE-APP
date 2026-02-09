from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlmodel import Session, select
from app.database.database import get_session
from app.models.tag import Tag
from app.schemas.tag import TagCreate, TagRead
from app.services.tag_service import TagService

router = APIRouter()


@router.post("/", response_model=TagRead)
def create_tag(
    tag: TagCreate,
    session: Session = Depends(get_session)
) -> TagRead:
    """
    Create a new tag.
    """
    try:
        # Use the service to create the tag
        db_tag = TagService.create_tag(session, tag)

        # Convert the SQLModel instance to a dictionary, excluding relationships to prevent circular reference
        tag_dict = db_tag.model_dump(exclude={'todos'})

        # Create the response object
        return TagRead(**tag_dict)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=List[TagRead])
def read_tags(
    skip: int = 0,
    limit: int = 20,
    session: Session = Depends(get_session)
) -> List[TagRead]:
    """
    Retrieve a list of tags.
    """
    # Use the service to get tags
    tags = TagService.get_tags(session, skip, limit)

    # Convert to response model, excluding relationships to prevent circular reference
    return [TagRead(**tag.model_dump(exclude={'todos'})) for tag in tags]