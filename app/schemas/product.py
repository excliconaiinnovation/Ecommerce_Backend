# app/schemas/product.py

from pydantic import BaseModel
from typing import List, Optional


# ======================================
# VARIANTS
# ======================================

class VariantCreate(BaseModel):
    size: str
    flavor: str


class VariantResponse(BaseModel):
    id: int
    size: str
    flavor: str

    class Config:
        from_attributes = True


# ======================================
# IMAGES
# ======================================

class ProductImageResponse(BaseModel):
    id: int
    image_url: str

    class Config:
        from_attributes = True


# ======================================
# CREATE PRODUCT
# ======================================

class ProductCreate(BaseModel):

    name: str
    brand: str
    category: str

    price: float
    salePrice: float

    stock: int

    description: str
    nutrition: str

    images: List[str]
    variants: List[VariantCreate]


# ======================================
# UPDATE PRODUCT
# ======================================

class ProductUpdate(BaseModel):

    name: Optional[str] = None
    brand: Optional[str] = None
    category: Optional[str] = None

    price: Optional[float] = None
    salePrice: Optional[float] = None

    stock: Optional[int] = None

    description: Optional[str] = None
    nutrition: Optional[str] = None


# ======================================
# RESPONSE
# ======================================

class ProductResponse(BaseModel):

    id: int

    name: str
    brand: str
    category: str

    price: float
    sale_price: float

    stock: int

    description: str
    nutrition: str

    images: List[ProductImageResponse]
    variants: List[VariantResponse]

    class Config:
        from_attributes = True