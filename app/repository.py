from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any, Iterable

from elasticsearch import Elasticsearch

from app.models import (
    AdoptablePet,
    AnyRecord,
    EmergencyResource,
    RescueVolunteer,
    Shelter,
    VeterinaryClinic,
)


AREA_COORDINATES: dict[str, tuple[float, float]] = {
    "koramangala": (12.9352, 77.6245),
    "indiranagar": (12.9716, 77.5946),
    "hsr layout": (12.9116, 77.6382),
    "whitefield": (12.9698, 77.7499),
    "jayanagar": (12.9250, 77.5838),
    "btm layout": (12.9167, 77.6101),
    "marathahalli": (12.9592, 77.7012),
    "yelahanka": (13.1007, 77.5963),
    "hebbal": (13.0358, 77.5970),
    "electronic city": (12.8456, 77.6603),
    "jp nagar": (12.9081, 77.5858),
    "hennur": (13.0358, 77.5840),
    "sarjapura road": (12.9539, 77.6354),
    "sadashiva nagar": (13.0189, 77.5653),
    "rajajinagar": (12.9915, 77.5543),
    "rr nagar": (12.9276, 77.5150),
}


def normalize_area(area: str | None) -> str | None:
    return area.strip().lower() if area else None


def coordinates_for_area(area: str | None) -> tuple[float, float] | None:
    normalized = normalize_area(area)
    return AREA_COORDINATES.get(normalized) if normalized else None


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    radius_km = 6371.0
    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)
    a = (
        math.sin(d_lat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(d_lon / 2) ** 2
    )
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return radius_km * c


def ensure_geo_points(record: dict[str, Any]) -> dict[str, Any]:
    location = record.get("location")
    if isinstance(location, dict) and "lat" in location and "lon" in location:
        location.setdefault("geo_point", {"lat": location["lat"], "lon": location["lon"]})
    return record


def parse_record(record: dict[str, Any]) -> AnyRecord:
    record = ensure_geo_points(record)
    record_type = record["type"]
    if record_type == "veterinary_clinic":
        return VeterinaryClinic.model_validate(record)
    if record_type == "animal_shelter":
        return Shelter.model_validate(record)
    if record_type == "adoptable_pet":
        return AdoptablePet.model_validate(record)
    if record_type == "rescue_volunteer":
        return RescueVolunteer.model_validate(record)
    if record_type == "emergency_resource":
        return EmergencyResource.model_validate(record)
    raise ValueError(f"Unsupported record type: {record_type}")


class Repository:
    def list_areas(self) -> list[str]:
        raise NotImplementedError

    def find_emergency_clinics(
        self,
        latitude: float,
        longitude: float,
        radius_km: float,
        limit: int = 5,
    ) -> list[VeterinaryClinic]:
        raise NotImplementedError

    def find_adoptable_pets(
        self,
        animal_type: str,
        size: str | None,
        age_category: str | None,
        temperament: str | None,
        area: str | None,
        urgent_only: bool,
        limit: int = 5,
    ) -> list[AdoptablePet]:
        raise NotImplementedError

    def find_rescuers(self, area: str | None, limit: int = 5) -> list[RescueVolunteer]:
        raise NotImplementedError

    def get_shelters(self, limit: int = 10) -> list[Shelter]:
        raise NotImplementedError

    def get_emergency_resources(self, limit: int = 10) -> list[EmergencyResource]:
        raise NotImplementedError


class LocalRepository(Repository):
    def __init__(self, data_file: Path):
        with data_file.open("r", encoding="utf-8") as handle:
            payload = json.load(handle)
        self.records = [parse_record(item) for item in payload]

    def _iter(self, cls: type[AnyRecord]) -> Iterable[AnyRecord]:
        return (record for record in self.records if isinstance(record, cls))

    def list_areas(self) -> list[str]:
        areas = {
            record.location.area
            for record in self.records
            if record.location and record.location.area
        }
        return sorted(areas)

    def find_emergency_clinics(
        self,
        latitude: float,
        longitude: float,
        radius_km: float,
        limit: int = 5,
    ) -> list[VeterinaryClinic]:
        matches: list[tuple[float, VeterinaryClinic]] = []
        for record in self._iter(VeterinaryClinic):
            clinic = record
            if not clinic.emergency_available or not clinic.location:
                continue
            distance = haversine_km(
                latitude,
                longitude,
                clinic.location.lat,
                clinic.location.lon,
            )
            if distance <= radius_km:
                matches.append((distance, clinic))
        matches.sort(key=lambda item: item[0])
        return [clinic for _, clinic in matches[:limit]]

    def find_adoptable_pets(
        self,
        animal_type: str,
        size: str | None,
        age_category: str | None,
        temperament: str | None,
        area: str | None,
        urgent_only: bool,
        limit: int = 5,
    ) -> list[AdoptablePet]:
        normalized_temp = temperament.strip().lower() if temperament else None
        normalized_area = normalize_area(area)
        scored: list[tuple[int, AdoptablePet]] = []
        for record in self._iter(AdoptablePet):
            pet = record
            if pet.animal_type.lower() != animal_type.lower():
                continue
            if size and pet.size.lower() != size.lower():
                continue
            if age_category and pet.age_category.lower() != age_category.lower():
                continue
            if urgent_only and not pet.urgent:
                continue
            if normalized_area and pet.location and normalize_area(pet.location.area) != normalized_area:
                continue

            score = 0
            if normalized_temp:
                lowered = [item.lower() for item in pet.temperament]
                if normalized_temp in lowered:
                    score += 4
                if normalized_temp in pet.description.lower():
                    score += 2
            if pet.urgent:
                score += 1
            if "apartment" in (pet.ideal_home or "").lower():
                score += 1
            scored.append((score, pet))

        scored.sort(key=lambda item: (item[0], item[1].urgent, -item[1].age_years), reverse=True)
        return [pet for _, pet in scored[:limit]]

    def find_rescuers(self, area: str | None, limit: int = 5) -> list[RescueVolunteer]:
        normalized_area = normalize_area(area)
        volunteers = list(self._iter(RescueVolunteer))
        if not normalized_area:
            return volunteers[:limit]
        ranked = [
            volunteer
            for volunteer in volunteers
            if any(normalize_area(service_area) == normalized_area for service_area in volunteer.service_areas)
        ]
        return ranked[:limit]

    def get_shelters(self, limit: int = 10) -> list[Shelter]:
        shelters = list(self._iter(Shelter))
        shelters.sort(key=lambda shelter: len(shelter.current_urgent_needs), reverse=True)
        return shelters[:limit]

    def get_emergency_resources(self, limit: int = 10) -> list[EmergencyResource]:
        return list(self._iter(EmergencyResource))[:limit]


class ElasticsearchRepository(Repository):
    def __init__(self, url: str, api_key: str, index_name: str):
        self.index_name = index_name
        self.client = Elasticsearch(url, api_key=api_key)

    def _search(self, body: dict[str, Any]) -> list[dict[str, Any]]:
        response = self.client.search(index=self.index_name, body=body)
        return [item["_source"] for item in response["hits"]["hits"]]

    def list_areas(self) -> list[str]:
        response = self.client.search(
            index=self.index_name,
            body={
                "size": 0,
                "aggs": {
                    "areas": {
                        "terms": {
                            "field": "location.area",
                            "size": 50,
                        }
                    }
                }
            },
        )
        buckets = response["aggregations"]["areas"]["buckets"]
        return sorted(bucket["key"] for bucket in buckets)

    def find_emergency_clinics(
        self,
        latitude: float,
        longitude: float,
        radius_km: float,
        limit: int = 5,
    ) -> list[VeterinaryClinic]:
        docs = self._search(
            {
                "query": {
                    "bool": {
                        "must": [
                            {"term": {"type": "veterinary_clinic"}},
                            {"term": {"emergency_available": True}},
                        ],
                        "filter": {
                            "geo_distance": {
                                "distance": f"{radius_km}km",
                                "location.geo_point": {"lat": latitude, "lon": longitude},
                            }
                        },
                    }
                },
                "sort": [
                    {
                        "_geo_distance": {
                            "location.geo_point": {"lat": latitude, "lon": longitude},
                            "order": "asc",
                            "unit": "km",
                        }
                    }
                ],
                "size": limit,
            }
        )
        return [VeterinaryClinic.model_validate(ensure_geo_points(doc)) for doc in docs]

    def find_adoptable_pets(
        self,
        animal_type: str,
        size: str | None,
        age_category: str | None,
        temperament: str | None,
        area: str | None,
        urgent_only: bool,
        limit: int = 5,
    ) -> list[AdoptablePet]:
        filters: list[dict[str, Any]] = [{"term": {"animal_type": animal_type}}]
        if size:
            filters.append({"term": {"size": size}})
        if age_category:
            filters.append({"term": {"age_category": age_category}})
        if area:
            filters.append({"term": {"location.area": area}})
        if urgent_only:
            filters.append({"term": {"urgent": True}})

        should: list[dict[str, Any]] = []
        if temperament:
            should.append({"term": {"temperament": temperament}})
            should.append({"match": {"description": temperament}})

        docs = self._search(
            {
                "query": {
                    "bool": {
                        "must": [{"term": {"type": "adoptable_pet"}}],
                        "filter": filters,
                        "should": should,
                    }
                },
                "size": limit,
            }
        )
        return [AdoptablePet.model_validate(ensure_geo_points(doc)) for doc in docs]

    def find_rescuers(self, area: str | None, limit: int = 5) -> list[RescueVolunteer]:
        should: list[dict[str, Any]] = []
        if area:
            should.append({"term": {"service_areas": area}})

        docs = self._search(
            {
                "query": {
                    "bool": {
                        "must": [{"term": {"type": "rescue_volunteer"}}],
                        "should": should,
                    }
                },
                "size": limit,
            }
        )
        return [RescueVolunteer.model_validate(ensure_geo_points(doc)) for doc in docs]

    def get_shelters(self, limit: int = 10) -> list[Shelter]:
        docs = self._search(
            {
                "query": {"term": {"type": "animal_shelter"}},
                "size": limit,
            }
        )
        return [Shelter.model_validate(ensure_geo_points(doc)) for doc in docs]

    def get_emergency_resources(self, limit: int = 10) -> list[EmergencyResource]:
        docs = self._search(
            {
                "query": {"term": {"type": "emergency_resource"}},
                "size": limit,
            }
        )
        return [EmergencyResource.model_validate(ensure_geo_points(doc)) for doc in docs]
