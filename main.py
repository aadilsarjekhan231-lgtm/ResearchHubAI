from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware

from routers import auth
from routers import workspace
from routers import paper
from routers.auth import get_current_user
from models.user import User

app = FastAPI()

# Include Routers
app.include_router(workspace.router)
app.include_router(paper.router)
app.include_router(auth.router)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "ResearchHub AI Backend Running"}


# ✅ Protected Route
@app.get("/me")
def read_current_user(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "email": current_user.email
    }