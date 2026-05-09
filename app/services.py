from __future__ import annotations

import json
from typing import Any

import boto3
from botocore.exceptions import BotoCoreError, ClientError

from app.config import Settings
from app.models import (
    AdoptionRequest,
    AdoptionResult,
    EmergencyRequest,
    EmergencyResult,
    ResourceRequest,
    ResourceResult,
)
from app.repository import Repository, coordinates_for_area


class BedrockNarrator:
    def __init__(self, settings: Settings):
        self.enabled = settings.enable_bedrock_summaries
        self.model_id = settings.bedrock_model_id
        self.client = None
        if self.enabled:
            self.client = boto3.client(
                "bedrock-runtime",
                region_name=settings.aws_runtime_region,
                aws_access_key_id=settings.aws_access_key_id,
                aws_secret_access_key=settings.aws_secret_access_key,
                aws_session_token=settings.aws_session_token,
            )

    def summarize(self, prompt: str, fallback: str) -> str:
        if not self.enabled or self.client is None:
            return fallback

        body = {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 300,
            "temperature": 0.4,
            "messages": [{"role": "user", "content": prompt}],
        }
        try:
            response = self.client.invoke_model(
                modelId=self.model_id,
                body=json.dumps(body),
                contentType="application/json",
                accept="application/json",
            )
            payload = json.loads(response["body"].read())
            content = payload.get("content", [])
            if content and isinstance(content, list):
                first = content[0]
                if isinstance(first, dict):
                    return first.get("text", fallback)
        except (BotoCoreError, ClientError, ValueError, KeyError):
            return fallback
        return fallback


class RescueCoordinatorService:
    def __init__(self, repository: Repository, narrator: BedrockNarrator):
        self.repository = repository
        self.narrator = narrator

    def list_areas(self) -> list[str]:
        return self.repository.list_areas()

    def handle_emergency(self, request: EmergencyRequest) -> EmergencyResult:
        coords = self._resolve_coordinates(request.location_area, request.latitude, request.longitude)
        clinics = self.repository.find_emergency_clinics(coords[0], coords[1], request.radius_km)
        volunteers = self.repository.find_rescuers(request.location_area)
        resources = self.repository.get_emergency_resources(limit=3)

        lines = []
        if clinics:
            lines.append(
                "Act quickly: call the nearest 24x7 clinic first, keep the animal warm, and avoid moving it roughly if there may be fractures."
            )
            closest = clinics[0]
            lines.append(
                f"Closest emergency option: {closest.name} in {closest.location.area if closest.location else 'Bengaluru'}."
            )
        else:
            lines.append(
                "I could not find nearby clinics in the currently indexed dataset for this location."
            )
            lines.append(
                "Please call a local emergency vet immediately and share coordinates; I can keep assisting step-by-step."
            )
            lines.append(
                "Current dataset coverage is strongest for Bengaluru and can be expanded to other cities."
            )
        if resources:
            lines.append(f"Backup helpline: {resources[0].name}.")

        fallback = " ".join(lines)
        if not clinics:
            summary = fallback
        else:
            prompt = self._prompt(
                "Summarize these emergency rescue search results with immediate next steps.",
                {
                    "request": request.model_dump(),
                    "clinics": [item.model_dump() for item in clinics],
                    "volunteers": [item.model_dump() for item in volunteers],
                    "resources": [item.model_dump() for item in resources],
                },
            )
            summary = self.narrator.summarize(prompt, fallback)
        return EmergencyResult(clinics=clinics, volunteers=volunteers, resources=resources, summary=summary)

    def handle_adoption(self, request: AdoptionRequest) -> AdoptionResult:
        pets = self.repository.find_adoptable_pets(
            animal_type=request.animal_type,
            size=request.size,
            age_category=request.age_category,
            temperament=request.temperament,
            area=request.area,
            urgent_only=request.urgent_only,
        )

        lines = ["These matches were ranked for lifestyle fit, temperament, and urgency."]
        if pets:
            lines.append(f"Top match: {pets[0].name} from {pets[0].shelter_name}.")
        if request.urgent_only:
            lines.append("Only urgent adoption cases were included.")

        fallback = " ".join(lines)
        prompt = self._prompt(
            "Explain these pet adoption matches for a Bengaluru user in a warm, practical tone.",
            {"request": request.model_dump(), "pets": [item.model_dump() for item in pets]},
        )
        summary = self.narrator.summarize(prompt, fallback)
        return AdoptionResult(pets=pets, summary=summary)

    def handle_resources(self, request: ResourceRequest) -> ResourceResult:
        shelters = self.repository.get_shelters() if request.include_shelters else []
        volunteers = self.repository.find_rescuers(request.area) if request.include_volunteers else []
        resources = self.repository.get_emergency_resources() if request.include_resources else []

        fallback = "Start with the shelters showing the most urgent needs, then use local rescuers and helplines to coordinate help."
        prompt = self._prompt(
            "Summarize these Bengaluru rescue resources and highlight the most urgent needs first.",
            {
                "request": request.model_dump(),
                "shelters": [item.model_dump() for item in shelters],
                "volunteers": [item.model_dump() for item in volunteers],
                "resources": [item.model_dump() for item in resources],
            },
        )
        summary = self.narrator.summarize(prompt, fallback)
        return ResourceResult(
            shelters=shelters,
            volunteers=volunteers,
            resources=resources,
            summary=summary,
        )

    @staticmethod
    def _prompt(instruction: str, payload: dict[str, Any]) -> str:
        return f"{instruction}\n\nContext:\n{json.dumps(payload, indent=2)}"

    @staticmethod
    def _resolve_coordinates(
        location_area: str | None,
        latitude: float | None,
        longitude: float | None,
    ) -> tuple[float, float]:
        if latitude is not None and longitude is not None:
            return latitude, longitude
        coords = coordinates_for_area(location_area)
        if coords:
            return coords
        raise ValueError("Provide either latitude/longitude or a known Bengaluru area.")
