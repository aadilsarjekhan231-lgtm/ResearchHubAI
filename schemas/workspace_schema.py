from pydantic import BaseModel

class WorkspaceCreate(BaseModel):
    name: str

class WorkspaceResponse(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True