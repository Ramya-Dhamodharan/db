from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Product(Base):
    __tablename__ = "products"

    id          = Column(Integer, primary_key=True, index=True)
    name        = Column(String, nullable=False)
    quantity    = Column(Integer, default=0)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"), nullable=True)
    created_at  = Column(DateTime(timezone=True), server_default=func.now())

    supplier    = relationship("Supplier", back_populates="products")
    order_items = relationship("OrderItem", back_populates="product")