from sqlalchemy import Column, Integer, ForeignKey, DateTime, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import enum

class OrderTypeEnum(str, enum.Enum):
    IN  = "IN"
    OUT = "OUT"

class OrderStatusEnum(str, enum.Enum):
    pending   = "pending"
    completed = "completed"

class Order(Base):
    __tablename__ = "orders"

    id          = Column(Integer, primary_key=True, index=True)
    order_type  = Column(Enum(OrderTypeEnum), nullable=False)
    status      = Column(Enum(OrderStatusEnum), default=OrderStatusEnum.pending)
    worker_id   = Column(Integer, ForeignKey("workers.id"), nullable=False)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"), nullable=True)
    created_at  = Column(DateTime(timezone=True), server_default=func.now())

    worker      = relationship("Worker", back_populates="orders")
    supplier    = relationship("Supplier", back_populates="orders")
    order_items = relationship("OrderItem", back_populates="order")