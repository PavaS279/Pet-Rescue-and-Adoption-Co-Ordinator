from __future__ import annotations

import json
from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    out_dir = root / "Docs" / "demo" / "evidence"
    out_dir.mkdir(parents=True, exist_ok=True)

    client = TestClient(app)

    emergency = client.post("/api/chat", json={"message": "I found an injured dog near Koramangala"}).json()
    adoption = client.post(
        "/api/chat",
        json={"message": "I want a calm, medium-sized dog for my apartment. I work from home."},
    ).json()
    resources = client.get("/api/resources").json()

    (out_dir / "emergency_response.json").write_text(json.dumps(emergency, indent=2), encoding="utf-8")
    (out_dir / "adoption_response.json").write_text(json.dumps(adoption, indent=2), encoding="utf-8")
    (out_dir / "resources_response.json").write_text(json.dumps(resources, indent=2), encoding="utf-8")

    print("demo-evidence-generated")
    print(str(out_dir))


if __name__ == "__main__":
    main()
