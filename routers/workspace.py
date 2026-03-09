from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models.workspace import Workspace
from schemas.workspace_schema import WorkspaceCreate, WorkspaceResponse
from utils.security import get_current_user
from models.user import User
from database import Base

Base.metadata.create_all(bind=engine)

router = APIRouter(prefix="/workspace", tags=["Workspace"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=WorkspaceResponse)
def create_workspace(
    workspace: WorkspaceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_workspace = Workspace(
        name=workspace.name,
        owner_id=current_user.id
    )

    db.add(new_workspace)
    db.commit()
    db.refresh(new_workspace)

    return new_workspace


@router.get("/", response_model=list[WorkspaceResponse])
def get_user_workspaces(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(Workspace).filter(
        Workspace.owner_id == current_user.id
    ).all()