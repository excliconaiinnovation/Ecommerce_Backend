from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db

from app.schemas.product import (
    ProductCreate,
    ProductUpdate,
    ProductResponse
)

from app.services.product_service import (
    create_product,
    get_products,
    get_single_product,
    update_product,
    delete_product
)

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


# CREATE PRODUCT
@router.post(
    "/",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def add_product(
    data: ProductCreate,
    db: Session = Depends(get_db)
):
    return create_product(db, data)


# GET ALL PRODUCTS
@router.get(
    "/",
    response_model=List[ProductResponse]
)
def all_products(
    page: int = Query(1, ge=1),
    limit: int = Query(10, le=100),
    search: str = "",
    category: str = "",
    db: Session = Depends(get_db)
):
    return get_products(
        db=db,
        page=page,
        limit=limit,
        search=search,
        category=category
    )


# GET SINGLE PRODUCT
@router.get(
    "/{product_id}",
    response_model=ProductResponse
)
def single_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    product = get_single_product(db, product_id)

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


# UPDATE PRODUCT
@router.put(
    "/{product_id}",
    response_model=ProductResponse
)
def edit_product(
    product_id: int,
    data: ProductUpdate,
    db: Session = Depends(get_db)
):

    product = update_product(
        db=db,
        product_id=product_id,
        data=data
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


# DELETE PRODUCT
@router.delete(
    "/{product_id}"
)
def remove_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    deleted = delete_product(db, product_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {
        "success": True,
        "message": "Product deleted successfully"
    }