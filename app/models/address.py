from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Float, DateTime, Index
from app.core.database import Base
from datetime import datetime

class Address(Base):
    __tablename__="addresses"
    __table_args__ = (
        Index(
            "idx_latitude_longitude",
            "latitude",
            "longitude",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    street: Mapped[str] = mapped_column(String(100), nullable=False)
    city: Mapped[str] = mapped_column(String(100), nullable=False)
    state: Mapped[str] = mapped_column(String(100), nullable=False)
    postal_code: Mapped[str] = mapped_column(String(20), nullable=False)
    country: Mapped[str] = mapped_column(String(100), nullable=False)
    longitude: Mapped[float] = mapped_column(Float, nullable=False)
    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now)

