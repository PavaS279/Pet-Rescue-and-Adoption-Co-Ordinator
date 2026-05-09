from __future__ import annotations

import json
from pathlib import Path

from app.repository import ensure_geo_points


def _normalize_contact(document: dict) -> dict:
    contact = document.get("contact")
    if isinstance(contact, str):
        document["contact"] = {"phone": contact}
    return document


def _documents_from_payload(payload: object) -> list[dict]:
    if isinstance(payload, list):
        return payload

    if not isinstance(payload, dict):
        raise TypeError("Input JSON must be either a list of documents or a grouped object.")

    documents: list[dict] = []
    for key in (
        "veterinary_clinics",
        "adoptable_pets",
        "animal_shelters",
        "rescue_volunteers",
        "emergency_resources",
    ):
        value = payload.get(key, [])
        if isinstance(value, list):
            documents.extend(value)
    return documents


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    source = root / "data" / "bangalore_pet_rescue_data.json"
    output = root / "data" / "bulk_data.ndjson"
    index_name = "bengaluru-pet-rescue"

    payload = json.loads(source.read_text(encoding="utf-8"))
    documents = _documents_from_payload(payload)

    with output.open("w", encoding="utf-8", newline="\n") as handle:
        for raw_document in documents:
            document = _normalize_contact(ensure_geo_points(raw_document))
            action = {"index": {"_index": index_name, "_id": document["id"]}}
            handle.write(json.dumps(action, ensure_ascii=True) + "\n")
            handle.write(json.dumps(document, ensure_ascii=True) + "\n")

    print(f"Wrote {len(documents)} documents to {output}")


if __name__ == "__main__":
    main()
