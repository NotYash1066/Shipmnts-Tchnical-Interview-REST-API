from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.schemas.connection import SendConnectionRequest, SendConnectionResponse

router = APIRouter(prefix="/connect", tags=["Connection"])

@router.post("/", response_model=SendConnectionResponse)
async def send_connection(current_user_id: str, conn: SendConnectionRequest, db: Session = Depends(get_db)):
    rec = conn

    db.add(rec)
    db.commit()
    db.refresh()
    return SendConnectionResponse(rec)
