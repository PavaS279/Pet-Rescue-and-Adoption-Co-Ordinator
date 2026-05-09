# Project Memory

## What This Project Is

`Pet Rescue & Adoption Coordinator` is a Bengaluru-focused assistant for:

- emergency animal rescue coordination
- adoption matching
- shelter and volunteer resource discovery

The docs consistently center three primary user flows:

1. Find the nearest emergency veterinary help for an injured animal.
2. Match adoptable pets to a user's home, lifestyle, and preferences.
3. Surface shelters, urgent needs, and rescue resources.

## Source Of Truth In This Repo

- [TASK_TRACKER.md](/G:/Pavan%20S/Pavan%20Tech/Hachnight_Hackthon_AWS_OpenClaw/Pet-Rescue-and-Adoption-Co-Ordinator/Docs/TASK_TRACKER.md)
- [implementation-instructions.md](/G:/Pavan%20S/Pavan%20Tech/Hachnight_Hackthon_AWS_OpenClaw/Pet-Rescue-and-Adoption-Co-Ordinator/Docs/implementation-instructions.md)
- [end-to-end-design.md](/G:/Pavan%20S/Pavan%20Tech/Hachnight_Hackthon_AWS_OpenClaw/Pet-Rescue-and-Adoption-Co-Ordinator/Docs/end-to-end-design.md)
- [pet-rescue-research.md](/G:/Pavan%20S/Pavan%20Tech/Hachnight_Hackthon_AWS_OpenClaw/Pet-Rescue-and-Adoption-Co-Ordinator/Docs/pet-rescue-research.md)

## Agreed MVP Shape From The Docs

- Primary city: Bengaluru
- Primary backend search store: Elasticsearch
- Primary conversational layer: Elastic Agent Builder
- Primary LLM integration: AWS Bedrock with Claude 3.5 Sonnet
- Hackathon-friendly fallback: manually seeded JSON data

## Critical Entities

- `veterinary_clinic`
- `animal_shelter`
- `adoptable_pet`
- `rescue_volunteer`
- `emergency_resource`

## Mandatory MVP Behaviors

### Emergency Flow

- take a location or Bengaluru area
- find nearby `veterinary_clinic` records with `emergency_available = true`
- rank by distance
- return actionable contact details and next steps
- optionally include rescue volunteers and helplines

### Adoption Flow

- filter `adoptable_pet` records by animal type, size, age, and temperament
- prefer lifestyle-fit explanations over raw listings
- highlight urgent adoption cases
- include shelter contact info and adoption guidance

### Resource Discovery Flow

- find shelters with urgent needs
- expose volunteer and emergency resource contacts
- support simple area-based lookup for rescuers

## Important Architecture Decisions Captured From Docs

- Geo search is a first-class requirement.
- Fast hackathon progress matters more than perfect production architecture.
- Manual seed data is explicitly acceptable.
- Actionable responses are more important than generic summaries.
- Every result should point the user to the next concrete step.

## Known Reference Data

Reference Bengaluru coordinates repeatedly used in the docs:

- Koramangala: `12.9352, 77.6245`
- Indiranagar: `12.9716, 77.5946`
- HSR Layout: `12.9116, 77.6382`
- Whitefield: `12.9698, 77.7499`
- Jayanagar: `12.9250, 77.5838`
- BTM Layout: `12.9167, 77.6101`
- Marathahalli: `12.9592, 77.7012`
- Yelahanka: `13.1007, 77.5963`
- Hebbal: `13.0358, 77.5970`
- Electronic City: `12.8456, 77.6603`

## Current Implementation Direction

Because the repo started as docs-only, the first code slice should provide:

1. a reusable sample dataset
2. Elasticsearch mapping and seeding utilities
3. a local FastAPI backend for the three core flows
4. optional Bedrock integration behind env configuration

This gives us a working app before credentials are available, and a clean path to the intended Elastic + AWS architecture after credentials are supplied.

## Credentials Still Needed For Live Integrations

To switch from local/demo mode to live cloud integrations, we will need:

- Elasticsearch endpoint
- Elasticsearch API key
- AWS Bedrock access key ID
- AWS Bedrock secret access key
- AWS session token if temporary credentials are used
- AWS region, expected as `us-east-1`
