"""Тонкая обёртка над LLM-провайдером.

Реальный вызов не включён намеренно — MVP должен работать и без ключа
(возвращая шаблонный черновик), чтобы конвейер можно было проверить
end-to-end до того, как подключён платный API.
"""

from app.config import settings


def generate_service_guide(brand: str, model: str, service_type: str) -> str:
    if not settings.llm_api_key:
        return (
            f"[ЧЕРНОВИК, LLM не подключён] Инструкция по замене «{service_type}» "
            f"для {brand} {model}. Заполните LLM_API_KEY в .env, чтобы Content "
            f"Agent генерировал текст через {settings.llm_model}."
        )

    # Место для реального вызова провайдера (Anthropic API и т.п.).
    raise NotImplementedError(
        "LLM_API_KEY задан, но вызов провайдера ещё не реализован — "
        "подключите клиента здесь."
    )
