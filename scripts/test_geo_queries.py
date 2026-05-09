from __future__ import annotations

from elasticsearch import Elasticsearch

from app.config import get_settings


def run_query(client: Elasticsearch, index_name: str, latitude: float, longitude: float, distance_km: int, emergency_only: bool) -> dict:
    must_filters: list[dict] = [{"term": {"type": "veterinary_clinic"}}]
    if emergency_only:
        must_filters.append({"term": {"emergency_available": True}})

    return client.search(
        index=index_name,
        body={
            "query": {
                "bool": {
                    "must": must_filters,
                    "filter": {
                        "geo_distance": {
                            "distance": f"{distance_km}km",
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
            "size": 10,
        },
    )


def print_results(title: str, response: dict) -> None:
    print(title)
    print(f"total={response['hits']['total']['value']}")
    for hit in response["hits"]["hits"]:
        print(f"{hit['_id']} | {hit['_source']['name']} | {hit['sort'][0]:.2f} km")
    print()


def main() -> None:
    settings = get_settings()
    client = Elasticsearch(settings.elasticsearch_url, api_key=settings.elasticsearch_api_key)

    koramangala = run_query(
        client=client,
        index_name=settings.elasticsearch_index,
        latitude=12.9352,
        longitude=77.6245,
        distance_km=10,
        emergency_only=False,
    )
    indiranagar = run_query(
        client=client,
        index_name=settings.elasticsearch_index,
        latitude=12.9716,
        longitude=77.5946,
        distance_km=15,
        emergency_only=True,
    )

    print_results("Koramangala vets within 10km", koramangala)
    print_results("Indiranagar emergency vets within 15km", indiranagar)


if __name__ == "__main__":
    main()
