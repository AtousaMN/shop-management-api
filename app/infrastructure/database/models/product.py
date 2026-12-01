from datetime import datetime
from decimal import Decimal
from uuid import UUID, uuid4

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Numeric,
    String,
    Text,
    func
)
from sqlalchemy.orm import Mapped, mapped_column
from app.infrastructure.database.base import Base


class ProductModel(Base):
    __tablename__ = "products"

    __table_args__ = (
        CheckConstraint(
            "price > 0",
            name="ck_products_positive_price",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        primary_key=True, default=uuid4
    )

    name: Mapped[str] = mapped_column(String(200))
    sku: Mapped[str] = mapped_column(
        String(50), unique=True
    )
    description: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )
    price: Mapped[Decimal] = mapped_column(Numeric(12, 2))

    category_id: Mapped[UUID] = mapped_column(
        ForeignKey("categories.id"), index=True
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean, default=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
