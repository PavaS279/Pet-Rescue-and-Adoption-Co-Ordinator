# DEMO-002 Slide Deck Outline

## Slide 1: Title
`Bengaluru Pet Rescue Coordinator`  
AI-powered emergency response and adoption matching

Footer:
- Team / presenter name
- Elastic + AWS hackathon

## Slide 2: Problem
- Rescue information is fragmented across organizations
- No unified emergency-first discovery
- Time lost in urgent situations
- Adoption matching often lacks lifestyle context

Example callout:
`2 AM injured animal: who is open and closest right now?`

## Slide 3: Solution
- Emergency vet routing by location
- Adoption matching by temperament and home fit
- Shelter and volunteer resource discovery

Core stack:
- Elasticsearch (geo + structured search)
- Bedrock model integration for response generation
- API-first architecture for web/agent interfaces

## Slide 4: Architecture
User -> API/Agent layer -> Elasticsearch index -> Bedrock summarization -> Actionable response

Data highlights:
- 22 Bengaluru records
- geo_point indexing
- emergency/adoption/resource entity types

## Slide 5: Impact and Scale
- Fast emergency guidance
- Better adoption fit quality
- Practical contact-first outputs
- Expandable to other cities with new datasets

### Speaker note
End with one measurable result:
`Integration scenarios INT-001/INT-002/INT-003 passed with live Elasticsearch mode.`
