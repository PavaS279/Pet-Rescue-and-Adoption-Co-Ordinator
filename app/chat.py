from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Any, Literal
from urllib.parse import quote_plus
from urllib.request import Request, urlopen
from uuid import uuid4

from botocore.exceptions import BotoCoreError, ClientError

from app.models import AdoptionRequest, EmergencyRequest, ResourceRequest
from app.repository import AREA_COORDINATES
from app.services import RescueCoordinatorService


@dataclass
class SessionState:
    last_flow: Literal["emergency", "adoption", "resource"] | None = None
    last_emergency_clinics: list[dict] = field(default_factory=list)
    last_adoption_pets: list[dict] = field(default_factory=list)
    awaiting_emergency_location: bool = False


class ChatCoordinator:
    def __init__(self, service: RescueCoordinatorService):
        self.service = service
        self.sessions: dict[str, SessionState] = {}
        self.geocode_cache: dict[str, tuple[float, float] | None] = {}
        self.llm_router_enabled = (
            service.narrator.enabled
            and service.narrator.client is not None
            and bool(service.narrator.model_id)
        )

    def handle_message(self, message: str, session_id: str | None = None) -> dict:
        normalized = message.strip().lower()
        sid = session_id or str(uuid4())
        state = self.sessions.setdefault(sid, SessionState())

        llm_decision = self._llm_decide_action(message, state)
        if llm_decision is not None:
            llm_result = self._handle_llm_decision(llm_decision, sid, state, normalized)
            if llm_result is not None:
                return llm_result

        if state.awaiting_emergency_location:
            coords = self._extract_coordinates(normalized)
            area = self._extract_area(normalized)
            if not coords and not area:
                coords = self._geocode_india_location(message)
            if coords or area:
                request = EmergencyRequest(
                    location_area=area,
                    latitude=coords[0] if coords else None,
                    longitude=coords[1] if coords else None,
                )
                result = self.service.handle_emergency(request)
                state.last_flow = "emergency"
                state.awaiting_emergency_location = False
                state.last_emergency_clinics = [clinic.model_dump() for clinic in result.clinics]
                return {
                    "session_id": sid,
                    "flow": "emergency",
                    "response": result.summary,
                    "clinics": state.last_emergency_clinics,
                }

        if "first one" in normalized and "open" in normalized and state.last_emergency_clinics:
            first = state.last_emergency_clinics[0]
            response = (
                f"Yes, {first['name']} is open now based on our emergency listing. "
                f"Hours: {first.get('hours', '24x7')}. Call {first.get('contact', {}).get('phone', 'the clinic number')}."
            )
            return {"session_id": sid, "flow": "emergency", "response": response}

        if ("first dog" in normalized or "first one" in normalized) and state.last_adoption_pets:
            pet = state.last_adoption_pets[0]
            response = (
                f"{pet['name']} is a {pet['age_years']}-year-old {pet['breed']} from {pet['shelter_name']}. "
                f"Temperament: {', '.join(pet.get('temperament', []))}. Contact: {pet.get('contact', {}).get('phone', 'shelter contact')}."
            )
            return {"session_id": sid, "flow": "adoption", "response": response}

        if "urgent homes" in normalized or "urgent adoption" in normalized:
            result = self.service.handle_adoption(
                AdoptionRequest(animal_type="dog", urgent_only=True)
            )
            state.last_flow = "adoption"
            state.last_adoption_pets = [pet.model_dump() for pet in result.pets]
            return {
                "session_id": sid,
                "flow": "adoption",
                "response": result.summary,
                "pets": state.last_adoption_pets,
            }

        is_adoption_intent = (
            "adopt" in normalized
            or "adoption" in normalized
            or ("want" in normalized and ("dog" in normalized or "cat" in normalized))
        )
        if is_adoption_intent:
            if "i want to adopt a dog" == normalized or normalized.endswith("adopt a dog"):
                response = (
                    "Great choice. What size dog are you looking for, do you live in an apartment or house, "
                    "and do you prefer calm, playful, adult, puppy, or senior?"
                )
                return {"session_id": sid, "flow": "adoption", "response": response}

            temperament = self._extract_temperament(normalized)
            size = self._extract_size(normalized)
            animal_type = "cat" if "cat" in normalized else "dog"
            result = self.service.handle_adoption(
                AdoptionRequest(animal_type=animal_type, size=size, temperament=temperament)
            )
            state.last_flow = "adoption"
            state.last_adoption_pets = [pet.model_dump() for pet in result.pets]
            return {
                "session_id": sid,
                "flow": "adoption",
                "response": result.summary,
                "pets": state.last_adoption_pets,
            }

        if any(token in normalized for token in ["injured", "emergency", "bleeding", "vet help"]):
            coords = self._extract_coordinates(normalized)
            area = self._extract_area(normalized)
            if not coords and not area:
                phrase = self._extract_location_phrase(message)
                coords = self._geocode_india_location(phrase or message)
            if not coords and not area:
                state.awaiting_emergency_location = True
                response = "I can help right away. Please share your city/area in India or coordinates so I can find the nearest emergency vets."
                return {"session_id": sid, "flow": "emergency", "response": response}

            request = EmergencyRequest(
                location_area=area,
                latitude=coords[0] if coords else None,
                longitude=coords[1] if coords else None,
            )
            result = self.service.handle_emergency(request)
            state.last_flow = "emergency"
            state.awaiting_emergency_location = False
            state.last_emergency_clinics = [clinic.model_dump() for clinic in result.clinics]
            return {
                "session_id": sid,
                "flow": "emergency",
                "response": result.summary,
                "clinics": state.last_emergency_clinics,
            }

        response = "I can help with emergency vet search, adoptions, or shelter resources. Tell me what you need."
        return {"session_id": sid, "flow": "resource", "response": response}

    def _handle_llm_decision(
        self,
        decision: dict[str, Any],
        sid: str,
        state: SessionState,
        normalized: str,
    ) -> dict[str, Any] | None:
        followup = decision.get("followup_reference", "none")
        if followup == "first_clinic_open" and state.last_emergency_clinics:
            first = state.last_emergency_clinics[0]
            response = self.service.narrator.summarize(
                prompt=(
                    "Respond to the user's follow-up about whether the first clinic is open. "
                    f"Clinic data: {json.dumps(first)}. Keep it brief and actionable."
                ),
                fallback=(
                    f"Yes, {first['name']} is open now based on our emergency listing. "
                    f"Hours: {first.get('hours', '24x7')}."
                ),
            )
            return {"session_id": sid, "flow": "emergency", "response": response}

        if followup == "first_pet_details" and state.last_adoption_pets:
            pet = state.last_adoption_pets[0]
            response = self.service.narrator.summarize(
                prompt=(
                    "Respond to the user's follow-up asking for more about the first pet. "
                    f"Pet data: {json.dumps(pet)}. Keep it concise and specific."
                ),
                fallback=(
                    f"{pet['name']} is a {pet['age_years']}-year-old {pet['breed']} from {pet['shelter_name']}."
                ),
            )
            return {"session_id": sid, "flow": "adoption", "response": response}

        intent = str(decision.get("intent", "")).lower()
        if intent == "emergency":
            area = decision.get("location_area") or self._extract_area(normalized)
            coordinates = decision.get("coordinates")
            lat = None
            lon = None
            if isinstance(coordinates, dict):
                lat = coordinates.get("lat")
                lon = coordinates.get("lon")

            if lat is None or lon is None:
                parsed = self._extract_coordinates(normalized)
                if parsed:
                    lat, lon = parsed

            if lat is None and lon is None:
                phrase = self._extract_location_phrase(normalized)
                geocoded = self._geocode_india_location(phrase or normalized)
                if geocoded:
                    lat, lon = geocoded

            if lat is None and lon is None and not area:
                state.awaiting_emergency_location = True
                ask = self.service.narrator.summarize(
                    prompt="Ask the user for city/area in India or coordinates to proceed with emergency vet search.",
                    fallback="Please share your city/area in India or coordinates so I can find the nearest emergency vets.",
                )
                return {"session_id": sid, "flow": "emergency", "response": ask}

            result = self.service.handle_emergency(
                EmergencyRequest(location_area=area, latitude=lat, longitude=lon)
            )
            state.awaiting_emergency_location = False
            state.last_flow = "emergency"
            state.last_emergency_clinics = [clinic.model_dump() for clinic in result.clinics]
            return {
                "session_id": sid,
                "flow": "emergency",
                "response": result.summary,
                "clinics": state.last_emergency_clinics,
            }

        if intent == "adoption":
            result = self.service.handle_adoption(
                AdoptionRequest(
                    animal_type=decision.get("animal_type") or ("cat" if "cat" in normalized else "dog"),
                    size=decision.get("size"),
                    age_category=decision.get("age_category"),
                    temperament=decision.get("temperament"),
                    urgent_only=bool(decision.get("urgent_only", False)),
                )
            )
            state.last_flow = "adoption"
            state.last_adoption_pets = [pet.model_dump() for pet in result.pets]
            return {
                "session_id": sid,
                "flow": "adoption",
                "response": result.summary,
                "pets": state.last_adoption_pets,
            }

        if intent == "resource":
            resources = self.service.handle_resources(
                request=ResourceRequest(area=decision.get("location_area"))
            )
            return {
                "session_id": sid,
                "flow": "resource",
                "response": resources.summary,
                "resources": [r.model_dump() for r in resources.resources],
            }

        return None

    def _llm_decide_action(self, message: str, state: SessionState) -> dict[str, Any] | None:
        if not self.llm_router_enabled:
            return None

        prompt = f"""
You are a routing model for an India-wide pet rescue assistant.
Return ONLY valid JSON with this exact schema:
{{
  "intent": "emergency|adoption|resource|general",
  "followup_reference": "none|first_clinic_open|first_pet_details",
  "location_area": string|null,
  "coordinates": {{"lat": number, "lon": number}}|null,
  "animal_type": "dog|cat"|null,
  "size": "small|medium|large"|null,
  "age_category": "puppy|adult|senior"|null,
  "temperament": string|null,
  "urgent_only": boolean
}}

Known seed areas:
{sorted(list(AREA_COORDINATES.keys()))}

Conversation state:
- last_flow: {state.last_flow}
- has_last_emergency: {bool(state.last_emergency_clinics)}
- has_last_adoption: {bool(state.last_adoption_pets)}
- awaiting_emergency_location: {state.awaiting_emergency_location}

User message:
{message}
"""
        body = {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 280,
            "temperature": 0,
            "messages": [{"role": "user", "content": prompt}],
        }
        try:
            response = self.service.narrator.client.invoke_model(
                modelId=self.service.narrator.model_id,
                body=json.dumps(body),
                contentType="application/json",
                accept="application/json",
            )
            payload = json.loads(response["body"].read())
            text = payload.get("content", [{}])[0].get("text", "")
            start = text.find("{")
            end = text.rfind("}")
            if start == -1 or end == -1 or end <= start:
                return None
            parsed = json.loads(text[start : end + 1])
            if "intent" not in parsed:
                return None
            return parsed
        except (BotoCoreError, ClientError, ValueError, KeyError, AttributeError):
            return None

    @staticmethod
    def _extract_area(message: str) -> str | None:
        aliases = {
            "rajajinagar": "rajajinagar",
            "rajaji nagar": "rajajinagar",
            "rr nagar": "rr nagar",
            "rajarajeshwari nagar": "rr nagar",
        }
        for alias, mapped in aliases.items():
            if alias in message and mapped in AREA_COORDINATES:
                return mapped.title()

        for area in AREA_COORDINATES:
            if area in message:
                return area.title()
        return None

    @staticmethod
    def _extract_coordinates(message: str) -> tuple[float, float] | None:
        match = re.search(r"(-?\d+\.\d+)\s*,\s*(-?\d+\.\d+)", message)
        if not match:
            return None
        return float(match.group(1)), float(match.group(2))

    @staticmethod
    def _extract_location_phrase(message: str) -> str | None:
        patterns = [
            r"\bnear\s+([a-zA-Z\s]+)$",
            r"\bin\s+([a-zA-Z\s]+)$",
            r"\bat\s+([a-zA-Z\s]+)$",
        ]
        for pattern in patterns:
            match = re.search(pattern, message, flags=re.IGNORECASE)
            if match:
                phrase = match.group(1).strip(" .,!?:;")
                if phrase:
                    return phrase
        return None

    def _geocode_india_location(self, text: str | None) -> tuple[float, float] | None:
        if not text:
            return None
        key = text.strip().lower()
        if not key:
            return None
        if key in self.geocode_cache:
            return self.geocode_cache[key]

        url = (
            "https://nominatim.openstreetmap.org/search"
            f"?q={quote_plus(text)}&format=json&limit=1&countrycodes=in"
        )
        request = Request(
            url,
            headers={"User-Agent": "pet-rescue-coordinator/1.0 (hackathon-demo)"},
        )
        try:
            with urlopen(request, timeout=5) as response:
                payload = json.loads(response.read().decode("utf-8"))
                if payload and isinstance(payload, list):
                    first = payload[0]
                    result = (float(first["lat"]), float(first["lon"]))
                    self.geocode_cache[key] = result
                    return result
        except Exception:
            pass

        self.geocode_cache[key] = None
        return None

    @staticmethod
    def _extract_temperament(message: str) -> str | None:
        for temperament in ("calm", "playful", "friendly", "gentle"):
            if temperament in message:
                return temperament
        return None

    @staticmethod
    def _extract_size(message: str) -> str | None:
        for size in ("small", "medium", "large"):
            if size in message:
                return size
        return None
