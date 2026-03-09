from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models.paper import Paper
from models.workspace import Workspace
from schemas.paper_schema import PaperCreate, PaperResponse
from utils.security import get_current_user
from models.user import User
from database import Base

Base.metadata.create_all(bind=engine)

router = APIRouter(prefix="/paper", tags=["Paper"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/{workspace_id}", response_model=PaperResponse)
def add_paper_to_workspace(
    workspace_id: int,
    paper: PaperCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    workspace = db.query(Workspace).filter(
        Workspace.id == workspace_id,
        Workspace.owner_id == current_user.id
    ).first()

    if not workspace:
        raise HTTPException(status_code=404, detail="Workspace not found")

    new_paper = Paper(
        title=paper.title,
        authors=paper.authors,
        summary=paper.summary,
        published=paper.published,
        workspace_id=workspace_id
    )

    db.add(new_paper)
    db.commit()
    db.refresh(new_paper)

    return new_paper


@router.get("/{workspace_id}", response_model=list[PaperResponse])
def get_workspace_papers(
    workspace_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(Paper).filter(
        Paper.workspace_id == workspace_id
    ).all()