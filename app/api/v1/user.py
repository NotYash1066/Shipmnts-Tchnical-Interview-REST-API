from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.schemas.user import CreateUserRequest, CreateUserResponse

router = APIRouter(prefix="/user", tags=["User"])

@router.post("/")
async def create_user(data: CreateUserRequest, db: Session = Depends(get_db)):
    db.add(data)
    db.commit()
    db.refresh()
    
    return CreateUserResponse(data)

