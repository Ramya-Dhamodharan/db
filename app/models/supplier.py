from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Supplier(Base):
    __tablename__ = "suppliers"

    id            = Column(Integer, primary_key=True, index=True)
    name          = Column(String, nullable=False)
    contact_email = Column(String, unique=True, nullable=False)
    phone         = Column(String, nullable=True)
    address       = Column(String, nullable=True)
    created_at    = Column(DateTime(timezone=True), server_default=func.now())

    products = relationship("Product", back_populates="supplier")
    orders   = relationship("Order", back_populates="supplier")