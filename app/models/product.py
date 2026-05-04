from sqlalchemy import Column, Integer, String, Float, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.db.session import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)
    brand = Column(String)
    category = Column(String)

    price = Column(Float)
    sale_price = Column(Float)

    stock = Column(Integer)

    description = Column(Text)
    nutrition = Column(Text)

    images = relationship(
        "ProductImage",
        back_populates="product",
        cascade="all, delete"
    )

    variants = relationship(
        "ProductVariant",
        back_populates="product",
        cascade="all, delete"
    )


class ProductImage(Base):
    __tablename__ = "product_images"

    id = Column(Integer, primary_key=True)
    image_url = Column(String)

    product_id = Column(Integer, ForeignKey("products.id"))

    product = relationship("Product", back_populates="images")


class ProductVariant(Base):
    __tablename__ = "product_variants"

    id = Column(Integer, primary_key=True)

    size = Column(String)
    flavor = Column(String)

    product_id = Column(Integer, ForeignKey("products.id"))

    product = relationship("Product", back_populates="variants")