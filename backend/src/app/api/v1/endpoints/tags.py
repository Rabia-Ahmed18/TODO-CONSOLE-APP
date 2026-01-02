from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlmodel import Session, select
from ..database.database import get_session
from ..models.tag import Tag
from ..schemas.tag import TagCreate, TagRead
from ..services.tag_service import TagService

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

        # Create the response object
        return TagRead.model_validate(db_tag)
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

    # Convert to response model
    return [TagRead.model_validate(tag) for tag in tags]