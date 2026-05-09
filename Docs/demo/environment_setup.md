# ENV-003 Development Environment Setup

This repo now has a working local + cloud-connected setup for the hackathon workflow.

## Verified workspace assets

- Data:
  - `data/bangalore_pet_rescue_data.json`
  - `data/sample_data_template.json`
  - `data/bulk_data.ndjson`
- Elasticsearch:
  - `config/index_mapping.json`
  - `scripts/seed_elasticsearch.py`
  - `scripts/test_geo_queries.py`
- Agent/demo:
  - `config/agent_prompt.md`
  - `config/agent_tools.json`
  - `config/agent_builder_setup.md`
  - `Docs/demo/demo_script.md`
  - `Docs/demo/slide_deck_outline.md`
  - `Docs/demo/screenshot_backup_checklist.md`
  - `Docs/demo/practice_runbook.md`

## Runtime commands

Install dependencies:

```bash
python -m pip install -e .[dev]
```

Run API:

```bash
uvicorn app.main:app --reload
```

Run integration scenarios:

```bash
python scripts/run_integration_scenarios.py
```

Generate demo evidence:

```bash
python scripts/generate_demo_evidence.py
```

## Console tabs to keep open during demo

1. Elastic Cloud / Kibana Dev Tools
2. AWS Bedrock Console (Model catalog / playground)
3. API docs at `http://127.0.0.1:8000/docs`
4. Demo script + slides in `Docs/demo/`

This satisfies ENV-003 for repeatable environment setup.
