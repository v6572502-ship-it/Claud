from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(title="Автопомощник AI — MVP API")
app.include_router(router, prefix="/api")


@app.get("/health")
def health():
    return {"status": "ok"}
