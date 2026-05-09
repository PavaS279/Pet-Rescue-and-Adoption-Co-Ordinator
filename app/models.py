from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


DocumentType = Literal[
    "veterinary_clinic",
    "animal_shelter",
    "adoptable_pet",
    "rescue_volunteer",
    "emergency_resource",
]


class ContactInfo(BaseModel):
    phone: str | None = None
    whatsapp: str | None = None
    email: str | None = None
    website: str | None = None
    helpline: str | None = None
    emergency: str | None = None


class LocationInfo(BaseModel):
    lat: float
    lon: float
    address: str | None = None
    area: str | None = None
    base: str | None = None
    geo_point: dict[str, float] | None = None


class MedicalStatus(BaseModel):
    vaccinated: bool | None = None
    sterilized: bool | None = None
    health: str | None = None
    special_needs: bool | str | None = None


class BaseRecord(BaseModel):
    id: str
    type: DocumentType
    name: str
    description: str
    location: LocationInfo | None = None
    contact: ContactInfo | str | None = None


class VeterinaryClinic(BaseRecord):
    type: Literal["veterinary_clinic"]
    hours: str | None = None
    services: list[str] = Field(default_factory=list)
    emergency_available: bool = False
    languages: list[str] = Field(default_factory=list)
    rating: float | None = None
    specialization: str | None = None


class Shelter(BaseRecord):
    type: Literal["animal_shelter"]
    hours: str | None = None
    services: list[str] = Field(default_factory=list)
    capacity: str | None = None
    adoption_fee: str | None = None
    requirements: str | None = None
    current_urgent_needs: list[str] = Field(default_factory=list)
    specialization: str | None = None


class AdoptablePet(BaseRecord):
    type: Literal["adoptable_pet"]
    animal_type: str
    breed: str
    age_years: float
    age_category: str
    gender: str
    size: str
    temperament: list[str] = Field(default_factory=list)
    medical_status: MedicalStatus = Field(default_factory=MedicalStatus)
    shelter_id: str
    shelter_name: str
    adoption_fee: str | None = None
    available_since: str | None = None
    ideal_home: str | None = None
    urgent: bool = False
    urgent_reason: str | None = None


class RescueVolunteer(BaseRecord):
    type: Literal["rescue_volunteer"]
    service_areas: list[str] = Field(default_factory=list)
    availability: str | None = None
    specialization: str | None = None
    response_time: str | None = None
    equipment: list[str] = Field(default_factory=list)


class EmergencyResource(BaseRecord):
    type: Literal["emergency_resource"]
    services: list[str] = Field(default_factory=list)
    coverage: str | None = None
    hours: str | None = None
    response_time: str | None = None
    cost: str | None = None
    languages: list[str] = Field(default_factory=list)


AnyRecord = VeterinaryClinic | Shelter | AdoptablePet | RescueVolunteer | EmergencyResource


class EmergencyRequest(BaseModel):
    location_area: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    radius_km: float = 10.0


class AdoptionRequest(BaseModel):
    animal_type: str = "dog"
    size: str | None = None
    age_category: str | None = None
    temperament: str | None = None
    area: str | None = None
    urgent_only: bool = False


class ResourceRequest(BaseModel):
    area: str | None = None
    include_shelters: bool = True
    include_resources: bool = True
    include_volunteers: bool = True


class EmergencyResult(BaseModel):
    clinics: list[VeterinaryClinic]
    volunteers: list[RescueVolunteer]
    resources: list[EmergencyResource]
    summary: str


class AdoptionResult(BaseModel):
    pets: list[AdoptablePet]
    summary: str


class ResourceResult(BaseModel):
    shelters: list[Shelter]
    volunteers: list[RescueVolunteer]
    resources: list[EmergencyResource]
    summary: str
