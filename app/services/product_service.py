# app/services/product_service.py

from sqlalchemy.orm import Session, joinedload

from app.models.product import (
    Product,
    ProductImage,
    ProductVariant
)


# ======================================
# CREATE PRODUCT
# ======================================

def create_product(db: Session, data):

    product = Product(
        name=data.name,
        brand=data.brand,
        category=data.category,
        price=data.price,
        sale_price=data.salePrice,
        stock=data.stock,
        description=data.description,
        nutrition=data.nutrition,
    )

    # ADD IMAGES
    product.images = [
        ProductImage(image_url=image)
        for image in data.images
    ]

    # ADD VARIANTS
    product.variants = [
        ProductVariant(
            size=variant.size,
            flavor=variant.flavor
        )
        for variant in data.variants
    ]

    db.add(product)

    db.commit()

    db.refresh(product)

    return product


# ======================================
# GET ALL PRODUCTS
# ======================================

def get_products(
    db: Session,
    page: int = 1,
    limit: int = 10,
    search: str = "",
    category: str = ""
):

    query = db.query(Product).options(
        joinedload(Product.images),
        joinedload(Product.variants)
    )

    # SEARCH
    if search:
        query = query.filter(
            Product.name.ilike(f"%{search}%")
        )

    # CATEGORY FILTER
    if category:
        query = query.filter(
            Product.category.ilike(f"%{category}%")
        )

    skip = (page - 1) * limit

    products = query.offset(skip).limit(limit).all()

    return products


# ======================================
# GET SINGLE PRODUCT
# ======================================

def get_single_product(
    db: Session,
    product_id: int
):

    product = db.query(Product).options(
        joinedload(Product.images),
        joinedload(Product.variants)
    ).filter(
        Product.id == product_id
    ).first()

    return product


# ======================================
# UPDATE PRODUCT
# ======================================

def update_product(
    db: Session,
    product_id: int,
    data
):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        return None

    update_data = data.dict(exclude_unset=True)

    for key, value in update_data.items():

        if key == "salePrice":
            setattr(product, "sale_price", value)

        else:
            setattr(product, key, value)

    db.commit()

    db.refresh(product)

    return product


# ======================================
# DELETE PRODUCT
# ======================================

def delete_product(
    db: Session,
    product_id: int
):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        return False

    db.delete(product)

    db.commit()

    return True