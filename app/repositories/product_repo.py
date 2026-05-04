from sqlalchemy.orm import Session
from app.models.product import Product

class ProductRepository:

    def create(self, db: Session, data):
        product = Product(**data.dict())
        db.add(product)
        db.commit()
        db.refresh(product)
        return product

    def get_all(self, db: Session):
        return db.query(Product).all()

    def get_by_id(self, db: Session, product_id: int):
        return db.query(Product).filter(Product.id == product_id).first()

    def update(self, db: Session, product, data):
        product.name = data.name
        product.price = data.price
        product.description = data.description
        db.commit()
        db.refresh(product)
        return product

    def delete(self, db: Session, product):
        db.delete(product)
        db.commit()