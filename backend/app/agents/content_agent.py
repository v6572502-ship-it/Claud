from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.agents.llm_client import generate_service_guide
from app.models import CarModel, ContentBlock, Service


def create_draft(db: Session, service_id: int) -> ContentBlock:
    """Генерирует черновик статьи по конкретному пункту ТО.

    Ответственность фактчекинга здесь намеренно не заложена — это отдельная
    роль (Fact Checker Agent на карте проекта), в MVP-срезе непроверенный
    текст должен явно оставаться в статусе 'draft' и не попадать на
    публикацию автоматически.
    """
    service = db.get(Service, service_id)
    if service is None:
        raise ValueError(f"service {service_id} not found")

    model = db.get(CarModel, service.model_id)
    if model is None:
        raise ValueError(f"model {service.model_id} not found")

    text = generate_service_guide(model.car.brand, model.name, service.service_type)

    content = ContentBlock(
        title=f"{model.car.brand} {model.name}: {service.service_type}",
        template_key="service_guide",
        status="draft",
        data_json={"service_id": service_id, "model_id": model.id, "body": text},
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc),
    )
    db.add(content)
    db.commit()
    db.refresh(content)
    return content
