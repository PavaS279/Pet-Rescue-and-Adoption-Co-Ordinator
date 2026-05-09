# Pet Rescue and Adoption Coordinator

This repo now contains the first working backend slice for the Bengaluru pet rescue project described in `Docs/`.

## What Works Today

- local API for emergency help, adoption matching, and shelter/resource discovery
- seeded Bengaluru sample data aligned to the hackathon docs
- Elasticsearch mapping and upload script
- optional AWS Bedrock response generation when credentials are configured

## Quick Start

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
python -m pip install -e .[dev]
```

3. Copy `.env.example` to `.env` and adjust values if needed.
4. Run the API:

```bash
uvicorn app.main:app --reload
```

5. Open:
   - `http://127.0.0.1:8000/` for the end-to-end web app UI
   - `http://127.0.0.1:8000/docs` for API docs/testing

## Runtime Modes

- `APP_MODE=local`: serves results from `data/bangalore_pet_rescue_data.json`
- `APP_MODE=elasticsearch`: reads from the configured Elasticsearch index

## Important Endpoints

- `GET /` (web UI)
- `GET /health`
- `GET /api/areas`
- `POST /api/emergency`
- `POST /api/adoptions`
- `GET /api/resources`
- `POST /api/chat`

## Seed Elasticsearch

After adding Elastic credentials to `.env`:

```bash
python scripts/seed_elasticsearch.py
```

## Credentials Needed For Live Integrations

- Elasticsearch URL
- Elasticsearch API key
- AWS Bedrock credentials

Until those are provided, the project is fully usable in local mode for development and demo preparation.
