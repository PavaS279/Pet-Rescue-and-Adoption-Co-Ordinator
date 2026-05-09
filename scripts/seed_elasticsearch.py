from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path

from elasticsearch import Elasticsearch
from elasticsearch import BadRequestError

from app.config import get_settings
from app.repository import ensure_geo_points


def _serverless_safe_mapping(mapping: dict) -> dict:
    adjusted = deepcopy(mapping)
    adjusted.pop("settings", None)
    return adjusted


def _normalize_record(record: dict) -> dict:
    normalized = ensure_geo_points(record)
    contact = normalized.get("contact")
    if isinstance(contact, str):
        normalized["contact"] = {"phone": contact}
    return normalized


def main() -> None:
    settings = get_settings()
    if not settings.elasticsearch_url or not settings.elasticsearch_api_key:
        raise RuntimeError("Set ELASTICSEARCH_URL and ELASTICSEARCH_API_KEY in .env first.")

    root = Path(__file__).resolve().parents[1]
    mapping_path = root / "config" / "index_mapping.json"
    data_path = root / settings.data_file

    client = Elasticsearch(settings.elasticsearch_url, api_key=settings.elasticsearch_api_key)

    with mapping_path.open("r", encoding="utf-8") as handle:
        mapping = json.load(handle)

    if client.indices.exists(index=settings.elasticsearch_index):
        client.indices.delete(index=settings.elasticsearch_index)

    try:
        client.indices.create(index=settings.elasticsearch_index, body=mapping)
    except BadRequestError as exc:
        message = str(exc)
        if "not available when running in serverless mode" not in message:
            raise
        client.indices.create(
            index=settings.elasticsearch_index,
            body=_serverless_safe_mapping(mapping),
        )

    with data_path.open("r", encoding="utf-8") as handle:
        records = [_normalize_record(item) for item in json.load(handle)]

    operations: list[dict] = []
    for record in records:
        operations.append({"index": {"_index": settings.elasticsearch_index, "_id": record["id"]}})
        operations.append(record)

    response = client.bulk(operations=operations, refresh=True)
    if response.get("errors"):
        failed = [
            item
            for item in response.get("items", [])
            if item.get("index", {}).get("error")
        ]
        raise RuntimeError(f"Bulk indexing failed for {len(failed)} records: {failed[:3]}")

    print(f"Indexed {len(records)} records into '{settings.elasticsearch_index}' on {settings.elasticsearch_url}.")


if __name__ == "__main__":
    main()
