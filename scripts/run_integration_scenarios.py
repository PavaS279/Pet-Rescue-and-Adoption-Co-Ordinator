from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app


def run() -> None:
    client = TestClient(app)

    # INT-001
    r1 = client.post("/api/chat", json={"message": "I found an injured dog near Koramangala"})
    r2 = client.post("/api/chat", json={"message": "There's an injured cat at coordinates 12.9716, 77.5946"})
    r3 = client.post("/api/chat", json={"message": "I need emergency vet help"})

    print("INT-001")
    print("scenario1", r1.status_code, r1.json().get("flow"), len(r1.json().get("clinics", [])))
    print("scenario2", r2.status_code, r2.json().get("flow"), len(r2.json().get("clinics", [])))
    print("scenario3", r3.status_code, r3.json().get("flow"), r3.json().get("response"))

    # INT-002
    a1 = client.post("/api/chat", json={"message": "I want to adopt a dog"})
    a2 = client.post(
        "/api/chat",
        json={"message": "I want a calm, medium-sized dog for my apartment. I work from home."},
    )
    a3 = client.post("/api/chat", json={"message": "Are there any pets that need urgent homes?"})

    print("INT-002")
    print("scenario1", a1.status_code, a1.json().get("flow"), a1.json().get("response"))
    print("scenario2", a2.status_code, a2.json().get("flow"), len(a2.json().get("pets", [])))
    print("scenario3", a3.status_code, a3.json().get("flow"), len(a3.json().get("pets", [])))

    # INT-003
    session_id = None
    t1 = client.post("/api/chat", json={"message": "I found an injured dog near Indiranagar"})
    session_id = t1.json().get("session_id")
    t2 = client.post(
        "/api/chat",
        json={"message": "What about the first one, are they open now?", "session_id": session_id},
    )
    t3 = client.post(
        "/api/chat",
        json={"message": "Can you also help me find a calm dog to adopt? I live in an apartment.", "session_id": session_id},
    )
    t4 = client.post(
        "/api/chat",
        json={"message": "Tell me more about the first dog", "session_id": session_id},
    )

    print("INT-003")
    print("turn1", t1.status_code, t1.json().get("flow"), len(t1.json().get("clinics", [])))
    print("turn2", t2.status_code, t2.json().get("flow"), t2.json().get("response"))
    print("turn3", t3.status_code, t3.json().get("flow"), len(t3.json().get("pets", [])))
    print("turn4", t4.status_code, t4.json().get("flow"), t4.json().get("response"))


if __name__ == "__main__":
    run()
