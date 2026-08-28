from datetime import datetime

from sqlalchemy import ForeignKey, JSON, Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base


class Car(Base):
    __tablename__ = "cars"

    id: Mapped[int] = mapped_column(primary_key=True)
    brand: Mapped[str]
    country: Mapped[str | None]
    logo_url: Mapped[str | None]
    is_active: Mapped[bool] = mapped_column(default=True)

    models: Mapped[list["CarModel"]] = relationship(back_populates="car")


class CarModel(Base):
    __tablename__ = "models"

    id: Mapped[int] = mapped_column(primary_key=True)
    car_id: Mapped[int] = mapped_column(ForeignKey("cars.id"))
    name: Mapped[str]
    generation: Mapped[str | None]
    start_year: Mapped[int | None]
    end_year: Mapped[int | None]
    body_type: Mapped[str | None]

    car: Mapped[Car] = relationship(back_populates="models")


class Service(Base):
    __tablename__ = "services"

    id: Mapped[int] = mapped_column(primary_key=True)
    model_id: Mapped[int] = mapped_column(ForeignKey("models.id"))
    service_type: Mapped[str]
    mileage_from: Mapped[int | None]
    description: Mapped[str | None]


class PartsCategory(Base):
    __tablename__ = "parts_categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    slug: Mapped[str] = mapped_column(unique=True)
    icon: Mapped[str | None]
    parent_id: Mapped[int | None] = mapped_column(ForeignKey("parts_categories.id"))


class Part(Base):
    __tablename__ = "parts"

    id: Mapped[int] = mapped_column(primary_key=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("parts_categories.id"))
    oem_number: Mapped[str]
    brand: Mapped[str | None]
    specs_json: Mapped[dict | None] = mapped_column(JSON)
    priority: Mapped[int] = mapped_column(default=0)


class PartCompatibility(Base):
    __tablename__ = "part_compatibility"

    id: Mapped[int] = mapped_column(primary_key=True)
    part_id: Mapped[int] = mapped_column(ForeignKey("parts.id"))
    model_id: Mapped[int] = mapped_column(ForeignKey("models.id"))
    engine_id: Mapped[int | None] = mapped_column(ForeignKey("engines.id"))
    gearbox_id: Mapped[int | None]
    notes: Mapped[str | None]


class Seller(Base):
    __tablename__ = "sellers"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    type: Mapped[str | None]
    program: Mapped[str | None]
    tracking_domain: Mapped[str | None]
    active: Mapped[bool] = mapped_column(default=True)


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    part_id: Mapped[int] = mapped_column(ForeignKey("parts.id"))
    seller_id: Mapped[int] = mapped_column(ForeignKey("sellers.id"))
    sku: Mapped[str | None]
    price: Mapped[float | None] = mapped_column(Numeric(10, 2))
    currency: Mapped[str] = mapped_column(default="RUB")
    availability: Mapped[bool] = mapped_column(default=True)
    last_update: Mapped[datetime]


class ContentBlock(Base):
    __tablename__ = "content_blocks"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    template_key: Mapped[str | None]
    status: Mapped[str] = mapped_column(default="draft")
    data_json: Mapped[dict | None] = mapped_column(JSON)
    created_at: Mapped[datetime]
    updated_at: Mapped[datetime]


class AffiliateClick(Base):
    __tablename__ = "affiliate_clicks"

    id: Mapped[int] = mapped_column(primary_key=True)
    content_id: Mapped[int | None] = mapped_column(ForeignKey("content_blocks.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    session_id: Mapped[str | None]
    clicked_at: Mapped[datetime]
