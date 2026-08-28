from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.agents.content_agent import create_draft
from app.agents.publisher_agent import publish
from app.db import get_db
from app.models import AffiliateClick, CarModel, ContentBlock, Part, PartCompatibility, Product
from app.schemas import ContentOut, ModelOut, PartOut, ProductOut

router = APIRouter()


@router.get("/models", response_model=list[ModelOut])
def list_models(car_id: int | None = None, db: Session = Depends(get_db)):
    stmt = select(CarModel)
    if car_id is not None:
        stmt = stmt.where(CarModel.car_id == car_id)
    return db.scalars(stmt).all()


@router.get("/models/{model_id}/parts", response_model=list[PartOut])
def parts_for_model(model_id: int, db: Session = Depends(get_db)):
    stmt = (
        select(Part)
        .join(PartCompatibility, PartCompatibility.part_id == Part.id)
        .where(PartCompatibility.model_id == model_id)
        .order_by(Part.priority.desc())
    )
    return db.scalars(stmt).all()


@router.get("/parts/{part_id}/products", response_model=list[ProductOut])
def products_for_part(part_id: int, db: Session = Depends(get_db)):
    stmt = (
        select(Product)
        .where(Product.part_id == part_id, Product.availability.is_(True))
        .order_by(Product.price.asc())
    )
    return db.scalars(stmt).all()


@router.get("/content", response_model=list[ContentOut])
def list_content(status: str | None = None, db: Session = Depends(get_db)):
    stmt = select(ContentBlock)
    if status is not None:
        stmt = stmt.where(ContentBlock.status == status)
    return db.scalars(stmt.order_by(ContentBlock.created_at.desc())).all()


@router.post("/content/draft", response_model=ContentOut)
def generate_draft(service_id: int, db: Session = Depends(get_db)):
    try:
        return create_draft(db, service_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/content/{content_id}/verify", response_model=ContentOut)
def verify_content(content_id: int, db: Session = Depends(get_db)):
    """Ручная верификация для MVP — заменяет отсутствующий Fact Checker Agent."""
    content = db.get(ContentBlock, content_id)
    if content is None:
        raise HTTPException(status_code=404, detail=f"content {content_id} not found")
    content.status = "verified"
    content.updated_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(content)
    return content


@router.post("/content/{content_id}/publish", response_model=ContentOut)
def publish_content(content_id: int, db: Session = Depends(get_db)):
    try:
        return publish(db, content_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/affiliate/click")
def track_click(
    product_id: int,
    content_id: int | None = None,
    session_id: str | None = None,
    db: Session = Depends(get_db),
):
    click = AffiliateClick(
        content_id=content_id,
        product_id=product_id,
        session_id=session_id,
        clicked_at=datetime.now(timezone.utc),
    )
    db.add(click)
    db.commit()
    return {"status": "ok", "click_id": click.id}
