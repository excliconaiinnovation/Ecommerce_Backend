from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.schemas.user import UserCreate, UserLogin
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Auth"])
service = AuthService()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/signup")
def signup(data: UserCreate, db: Session = Depends(get_db)):
    return service.signup(db, data)


@router.post("/login")
def login(data: UserLogin, db: Session = Depends(get_db)):
    return service.login(db, data)