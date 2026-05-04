from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db.session import engine, Base

from app.models import product, user

from app.api.routes.product import router as product_router
from app.api.routes.auth import router as auth_router

app = FastAPI(title="Ecommerce API 🚀")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# CREATE TABLES
@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

# ROUTES
app.include_router(product_router)
app.include_router(auth_router)

@app.get("/")
def root():
    return {"message": "Ecommerce API running 🚀"}