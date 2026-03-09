from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from database import Base

class Paper(Base):
    __tablename__ = "papers"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    authors = Column(String)
    summary = Column(Text)
    published = Column(String)

    workspace_id = Column(Integer, ForeignKey("workspaces.id"))

    workspace = relationship("Workspace")