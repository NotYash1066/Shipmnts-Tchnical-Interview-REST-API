from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.schemas.user import CreateUserRequest, CreateUserResponse

router = APIRouter(prefix="/users", tags=["User"])

@router.post("/")
async def create_user(data: CreateUserRequest, db: Session = Depends(get_db)):
    res = db.add(data)
    db.commit()
    db.refresh(data)
    
    return res

