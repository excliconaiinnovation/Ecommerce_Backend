from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext
import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey")  # fallback
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

# ✅ hash password (fixed)
def hash_password(password: str):
    password = password[:72]  # bcrypt limit fix
    return pwd_context.hash(password)


# ✅ verify password (fixed)
def verify_password(plain, hashed):
    plain = plain[:72]  # same fix here
    return pwd_context.verify(plain, hashed)


# ✅ create token
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(hours=24)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)