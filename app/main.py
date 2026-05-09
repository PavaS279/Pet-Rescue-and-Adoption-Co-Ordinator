from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from app.chat import ChatCoordinator
from app.config import Settings, get_settings
from app.models import AdoptionRequest, EmergencyRequest, ResourceRequest
from app.repository import ElasticsearchRepository, LocalRepository, Repository
from app.services import BedrockNarrator, RescueCoordinatorService


class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name, version="0.1.0")
    chat = get_chat()
    web_file = Path(__file__).resolve().parents[1] / "web" / "index.html"

    @app.get("/")
    def web_ui():
        return FileResponse(web_file)

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "mode": settings.app_mode}

    @app.get("/api/areas")
    def list_areas() -> dict[str, list[str]]:
        service = get_service()
        return {"areas": service.list_areas()}

    @app.post("/api/emergency")
    def emergency(request: EmergencyRequest):
        service = get_service()
        try:
            return service.handle_emergency(request)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @app.post("/api/adoptions")
    def adoptions(request: AdoptionRequest):
        service = get_service()
        return service.handle_adoption(request)

    @app.get("/api/resources")
    def resources(area: str | None = None):
        service = get_service()
        request = ResourceRequest(area=area)
        return service.handle_resources(request)

    @app.post("/api/chat")
    def chat_message(request: ChatRequest):
        payload = chat.handle_message(request.message, request.session_id)
        payload["meta"] = {
            "app_mode": settings.app_mode,
            "uses_elasticsearch": settings.app_mode.lower() == "elasticsearch",
            "bedrock_summaries_enabled": settings.enable_bedrock_summaries,
            "bedrock_model_id": settings.bedrock_model_id if settings.enable_bedrock_summaries else None,
        }
        return payload

    return app


@lru_cache
def get_repository() -> Repository:
    settings: Settings = get_settings()
    if settings.app_mode.lower() == "elasticsearch":
        if not settings.elasticsearch_url or not settings.elasticsearch_api_key:
            raise RuntimeError("Elasticsearch mode requires ELASTICSEARCH_URL and ELASTICSEARCH_API_KEY.")
        return ElasticsearchRepository(
            url=settings.elasticsearch_url,
            api_key=settings.elasticsearch_api_key,
            index_name=settings.elasticsearch_index,
        )
    return LocalRepository(settings.data_file)


@lru_cache
def get_service() -> RescueCoordinatorService:
    settings = get_settings()
    repository = get_repository()
    narrator = BedrockNarrator(settings)
    return RescueCoordinatorService(repository=repository, narrator=narrator)


@lru_cache
def get_chat() -> ChatCoordinator:
    return ChatCoordinator(get_service())


app = create_app()
