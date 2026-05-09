from pathlib import Path

from app.repository import LocalRepository, coordinates_for_area


def test_area_lookup_has_koramangala():
    assert coordinates_for_area("Koramangala") == (12.9352, 77.6245)


def test_local_emergency_search_returns_results():
    repository = LocalRepository(Path("data/bangalore_pet_rescue_data.json"))
    clinics = repository.find_emergency_clinics(12.9352, 77.6245, radius_km=10)
    assert clinics
    assert clinics[0].emergency_available is True


def test_local_adoption_search_can_find_calm_dogs():
    repository = LocalRepository(Path("data/bangalore_pet_rescue_data.json"))
    pets = repository.find_adoptable_pets(
        animal_type="dog",
        size="medium",
        age_category=None,
        temperament="calm",
        area=None,
        urgent_only=False,
    )
    assert pets
    assert any("calm" in [trait.lower() for trait in pet.temperament] for pet in pets)
