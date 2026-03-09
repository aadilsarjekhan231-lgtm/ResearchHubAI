from pydantic import BaseModel

class PaperCreate(BaseModel):
    title: str
    authors: str
    summary: str
    published: str

class PaperResponse(BaseModel):
    id: int
    title: str
    authors: str
    summary: str
    published: str

    class Config:
        orm_mode = True