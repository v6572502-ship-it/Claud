from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models import ContentBlock


def publish(db: Session, content_id: int) -> ContentBlock:
    """Переводит контент в 'published'.

    Требует статус 'verified' — прямой переход из 'draft' запрещён, чтобы
    конвейер не мог случайно опубликовать непроверенный текст о совместимости
    запчастей (см. риск из ревью проекта).
    """
    content = db.get(ContentBlock, content_id)
    if content is None:
        raise ValueError(f"content {content_id} not found")
    if content.status != "verified":
        raise ValueError(
            f"content {content_id} has status '{content.status}', expected 'verified'"
        )

    content.status = "published"
    content.updated_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(content)
    return content
