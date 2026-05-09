from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Literal
from uuid import uuid4

from app.models import AdoptionRequest, EmergencyRequest
from app.repository import AREA_COORDINATES
from app.services import RescueCoordinatorService


@dataclass
class SessionState:
    last_flow: Literal["emergency", "adoption", "resource"] | None = None
    last_emergency_clinics: list[dict] = field(default_factory=list)
    last_adoption_pets: list[dict] = field(default_factory=list)


class ChatCoordinator:
    def __init__(self, service: RescueCoordinatorService):
        self.service = service
        self.sessions: dict[str, SessionState] = {}

    def handle_message(self, message: str, session_id: str | None = None) -> dict:
        normalized = message.strip().lower()
        sid = session_id or str(uuid4())
        state = self.sessions.setdefault(sid, SessionState())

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
                response = "I can help right away. Please share your Bengaluru area or coordinates so I can find the nearest emergency vets."
                return {"session_id": sid, "flow": "emergency", "response": response}

            request = EmergencyRequest(
                location_area=area,
                latitude=coords[0] if coords else None,
                longitude=coords[1] if coords else None,
            )
            result = self.service.handle_emergency(request)
            state.last_flow = "emergency"
            state.last_emergency_clinics = [clinic.model_dump() for clinic in result.clinics]
            return {
                "session_id": sid,
                "flow": "emergency",
                "response": result.summary,
                "clinics": state.last_emergency_clinics,
            }

        response = "I can help with emergency vet search, adoptions, or shelter resources. Tell me what you need."
        return {"session_id": sid, "flow": "resource", "response": response}

    @staticmethod
    def _extract_area(message: str) -> str | None:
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
