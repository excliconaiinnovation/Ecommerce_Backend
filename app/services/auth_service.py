from fastapi import HTTPException
from app.repositories.user_repo import UserRepository
from app.core.security import hash_password, verify_password, create_access_token

repo = UserRepository()

class AuthService:

    def signup(self, db, data):
        existing = repo.get_by_email(db, data.email)
        if existing:
            raise HTTPException(400, "Email already exists")

        hashed = hash_password(data.password)
        user = repo.create(db, data.email, hashed)

        token = create_access_token({"user_id": user.id})

        return {"access_token": token, "token_type": "bearer"}


    def login(self, db, data):
        user = repo.get_by_email(db, data.email)

        if not user or not verify_password(data.password, user.password):
            raise HTTPException(401, "Invalid credentials")

        token = create_access_token({"user_id": user.id})

        return {"access_token": token, "token_type": "bearer"}

service = AuthService()