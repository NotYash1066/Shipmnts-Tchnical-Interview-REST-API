from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_db
# from app.schemas import SendConnectionRequest, SendConnectionResponse

router = APIRouter(prefix="/rates", tags=["Rates"])

@router.get("/")
async def get_rates(db: Session = Depends(get_db)):
    res = db.query().all()

    return res
