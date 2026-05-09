# Pet Rescue & Adoption Coordinator - End-to-End Design Document

## Executive Summary

**Project**: Bengaluru Pet Rescue & Adoption Coordinator
**Objective**: AI-powered agent to coordinate emergency pet rescue, match adoptable animals with homes, and connect rescue resources across Bengaluru's fragmented animal welfare ecosystem
**Timeline**: 3.5 hours (hackathon build)
**Target Users**: Pet owners, rescuers, shelters, veterinarians, adoption seekers

---

## Table of Contents

1. [System Overview](#system-overview)
2. [Architecture Design](#architecture-design)
3. [Component Specifications](#component-specifications)
4. [Data Model](#data-model)
5. [API Specifications](#api-specifications)
6. [User Flows](#user-flows)
7. [Integration Points](#integration-points)
8. [Security & Privacy](#security--privacy)
9. [Scalability Considerations](#scalability-considerations)
10. [Deployment Strategy](#deployment-strategy)
11. [Monitoring & Observability](#monitoring--observability)
12. [Future Enhancements](#future-enhancements)

---

## 1. System Overview

### 1.1 Problem Statement

Bengaluru's animal rescue ecosystem is highly fragmented:
- **10+ organizations** operating independently (CUPA, Charlie's, CARE, etc.)
- **No centralized discovery** for emergency veterinary services
- **Scattered information** across websites, WhatsApp groups, Facebook pages
- **Critical time loss** in emergencies (2am injured animal scenario)
- **Suboptimal adoption matching** - people don't know which shelter has which animals

### 1.2 Solution Vision

A conversational AI agent that:
1. **Coordinates emergencies** - Find nearest 24x7 vet in seconds
2. **Matches adoptions** - Intelligent pet-to-home matching based on lifestyle
3. **Connects resources** - Link volunteers, shelters, supplies, expertise
4. **Provides actionable guidance** - Every response includes next steps

### 1.3 Core Capabilities

| Capability | Description | Technical Approach |
|------------|-------------|-------------------|
| **Emergency Response** | Find 24x7 vets, rescuers, ambulances by location | Geo-spatial search with distance ranking |
| **Semantic Adoption Matching** | Match pets to homes based on lifestyle, not just keywords | Vector embeddings + temperament analysis |
| **Multi-source Data Aggregation** | Unified view across CUPA, Charlie's, vet directories | Web crawling + manual curation + API integration |
| **Natural Language Interface** | Conversational queries in English/Kannada | LLM-powered agent (Claude 3.5 Sonnet) |
| **Real-time Availability** | Current shelter capacity, vet hours, rescue status | Live data pipeline with refresh cadence |

### 1.4 Success Metrics

**Functional Metrics**:
- Query response time: <3 seconds (P95)
- Search accuracy: >90% relevant results in top 3
- Geo-search precision: <500m error for location-based queries

**Business Metrics**:
- Adoption conversion: Track successful matches
- Emergency response time: Measure time-to-vet-contact
- Resource utilization: Shelter capacity optimization

**Hackathon Metrics**:
- Real-world impact score: 20/25
- Data effort score: 12/15
- Technical depth score: 38/40 (Elastic + AWS)

---

## 2. Architecture Design

### 2.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER LAYER                               │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐        │
│  │ Web Chat │  │  Mobile  │  │ WhatsApp │  │  Alexa   │        │
│  │          │  │   App    │  │   Bot    │  │  Skill   │        │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘        │
└───────┼─────────────┼─────────────┼─────────────┼───────────────┘
        │             │             │             │
        └─────────────┴─────────────┴─────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    ELASTIC AGENT BUILDER                         │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  Intent Recognition │ Context Management │ Tool Routing   │  │
│  └───────────────────────────────────────────────────────────┘  │
│                         │                                        │
│         ┌───────────────┼───────────────┐                       │
│         ▼               ▼               ▼                       │
│  ┌──────────┐    ┌──────────┐   ┌──────────┐                  │
│  │Elasticsearch│   │  Bedrock │   │ External │                  │
│  │   Tools    │   │   LLM    │   │   APIs   │                  │
│  └──────────┘    └──────────┘   └──────────┘                  │
└─────────────────────────────────────────────────────────────────┘
        │                  │                │
        ▼                  ▼                ▼
┌─────────────────────────────────────────────────────────────────┐
│                      DATA & SERVICES LAYER                       │
│  ┌──────────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  Elasticsearch   │  │  AWS Bedrock │  │  Google Maps │      │
│  │   Cluster        │  │   Claude 3.5 │  │     API      │      │
│  │                  │  │   Sonnet     │  │              │      │
│  │ • Geo-spatial    │  │              │  │ Geocoding    │      │
│  │ • Vector search  │  │ • Response   │  │ Directions   │      │
│  │ • Aggregations   │  │   generation │  │              │      │
│  └──────────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────────┘
        ▲                                    ▲
        │                                    │
        │          DATA INGESTION LAYER     │
┌───────┴────────────────────────────────────┴──────────────────┐
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │
│  │ Elastic      │  │   Manual     │  │   API        │        │
│  │ Open Crawler │  │   Curation   │  │   Connectors │        │
│  │              │  │              │  │              │        │
│  │ • CUPA site  │  │ • Vet data   │  │ • JustDial  │        │
│  │ • Charlie's  │  │ • Rescuers   │  │ • Google    │        │
│  └──────────────┘  └──────────────┘  └──────────────┘        │
│                                                                │
│              ┌──────────────────────────┐                     │
│              │  Data Quality Pipeline   │                     │
│              │  • Deduplication         │                     │
│              │  • Geocoding             │                     │
│              │  • Normalization         │                     │
│              │  • Validation            │                     │
│              └──────────────────────────┘                     │
└────────────────────────────────────────────────────────────────┘
```

### 2.2 Component Interaction Flow

**Example: Emergency Vet Search**

```
User Input: "I found an injured dog near Koramangala"
    │
    ▼
┌─────────────────────────────────────┐
│ Elastic Agent Builder                │
│ • Parse intent: EMERGENCY            │
│ • Extract entities:                  │
│   - location: "Koramangala"          │
│   - situation: "injured dog"         │
│   - urgency: HIGH                    │
└─────────────────┬───────────────────┘
                  │
                  ▼
┌─────────────────────────────────────┐
│ Geocoding Service (Google Maps)     │
│ "Koramangala" → 12.9352, 77.6245    │
└─────────────────┬───────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────┐
│ Elasticsearch Query                                  │
│ GET /bengaluru-pet-rescue/_search                   │
│ {                                                    │
│   "query": {                                         │
│     "bool": {                                        │
│       "must": [                                      │
│         { "term": { "type": "veterinary_clinic" }},  │
│         { "term": { "emergency_available": true }}   │
│       ],                                             │
│       "filter": {                                    │
│         "geo_distance": {                            │
│           "distance": "10km",                        │
│           "location.geo_point": {                    │
│             "lat": 12.9352, "lon": 77.6245           │
│           }                                          │
│         }                                            │
│       }                                              │
│     }                                                │
│   },                                                 │
│   "sort": [ "_geo_distance" ]                       │
│ }                                                    │
└─────────────────┬───────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────┐
│ Results (sorted by distance):                       │
│ 1. Cessna Lifeline (4.2 km)                         │
│ 2. KARUNA Animal Hospital (5.8 km)                  │
│ 3. Whiskers N Paws (6.1 km)                         │
└─────────────────┬───────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────┐
│ AWS Bedrock (Claude 3.5 Sonnet)                     │
│ Prompt:                                             │
│ "Format emergency vet results for injured dog       │
│  in Koramangala. Prioritize urgency, include        │
│  actionable contact info and directions."           │
│                                                      │
│ Context: [3 vet records with full details]          │
└─────────────────┬───────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────┐
│ Generated Response:                                  │
│                                                      │
│ "I understand this is urgent. Here are the          │
│  nearest 24x7 emergency vets:                       │
│                                                      │
│  1. **Cessna Lifeline** (4.2 km - closest)          │
│     📞 Call NOW: +91-80-4151-5555                   │
│     📱 WhatsApp: +91-98860-12345                    │
│     📍 16th Main Rd, Koramangala                    │
│     ⚕️ Ambulance + ICU available                    │
│     🗺️ [Get Directions]                             │
│                                                      │
│  IMMEDIATE STEPS:                                   │
│  1. Call Cessna Lifeline now                        │
│  2. Apply pressure to wounds with clean cloth       │
│  3. Keep dog warm and calm                          │
│  4. If unable to transport, request ambulance"      │
└─────────────────┬───────────────────────────────────┘
                  │
                  ▼
                User receives actionable guidance
```

### 2.3 Data Flow Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    DATA SOURCES (External)                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Public Websites          APIs                 Manual Entry     │
│  ┌──────────────┐    ┌──────────┐         ┌─────────────┐     │
│  │ CUPA         │    │ Google   │         │ Volunteer   │     │
│  │ Charlie's    │    │ Maps     │         │ Network     │     │
│  │ CARE         │    │ JustDial │         │ Vet List    │     │
│  └──────┬───────┘    └────┬─────┘         └──────┬──────┘     │
│         │                 │                       │             │
└─────────┼─────────────────┼───────────────────────┼─────────────┘
          │                 │                       │
          ▼                 ▼                       ▼
┌─────────────────────────────────────────────────────────────────┐
│                    INGESTION LAYER                               │
├─────────────────────────────────────────────────────────────────┤
│  ┌────────────────────────────────────────────────────────┐     │
│  │          Elastic Open Crawler                          │     │
│  │  • Scheduled crawls (daily)                            │     │
│  │  • robots.txt compliance                               │     │
│  │  • Rate limiting                                       │     │
│  │  • Content extraction                                  │     │
│  └─────────────────────┬──────────────────────────────────┘     │
│                        │                                         │
│  ┌────────────────────────────────────────────────────────┐     │
│  │          Data Processing Pipeline                      │     │
│  │                                                         │     │
│  │  Stage 1: Extraction                                   │     │
│  │  • HTML → Structured JSON                              │     │
│  │  • Field mapping (name, address, phone)                │     │
│  │  • Entity recognition                                  │     │
│  │                                                         │     │
│  │  Stage 2: Enrichment                                   │     │
│  │  • Geocoding: Address → lat/lon                        │     │
│  │  • Phone normalization: +91-XXXXXXXXXX                 │     │
│  │  • Area tagging: "Koramangala", "Indiranagar"          │     │
│  │                                                         │     │
│  │  Stage 3: Validation                                   │     │
│  │  • Required field checks                               │     │
│  │  • Coordinate validation (Bangalore bounds)            │     │
│  │  • Duplicate detection                                 │     │
│  │                                                         │     │
│  │  Stage 4: Transformation                               │     │
│  │  • Generate embeddings (description field)             │     │
│  │  • Create geo_point from lat/lon                       │     │
│  │  • Add metadata (source, timestamp)                    │     │
│  └─────────────────────┬──────────────────────────────────┘     │
└────────────────────────┼────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    STORAGE LAYER                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌───────────────────────────────────────────────────────┐     │
│  │         Elasticsearch Cluster                          │     │
│  │  Index: bengaluru-pet-rescue                           │     │
│  │                                                         │     │
│  │  Shards: 1 primary, 0 replicas (hackathon)            │     │
│  │  Documents: ~100 records                               │     │
│  │  Size: ~2 MB                                           │     │
│  │                                                         │     │
│  │  Document Types:                                       │     │
│  │  • veterinary_clinic (5)                               │     │
│  │  • animal_shelter (2)                                  │     │
│  │  • adoptable_pet (10)                                  │     │
│  │  • rescue_volunteer (2)                                │     │
│  │  • emergency_resource (2)                              │     │
│  │                                                         │     │
│  │  Mappings:                                             │     │
│  │  • text fields: name, description                      │     │
│  │  • keyword fields: type, breed, area                   │     │
│  │  • geo_point: location.geo_point                       │     │
│  │  • dense_vector: description_embedding (768 dims)      │     │
│  │  • nested: contact{}, medical_status{}                 │     │
│  └───────────────────────┬───────────────────────────────┘     │
└────────────────────────────┼──────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    QUERY LAYER                                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Query Types:                                                    │
│                                                                  │
│  1. Geo-Spatial Search                                          │
│     • Find entities within radius                               │
│     • Sort by distance                                          │
│     • Filter by availability (24x7)                             │
│                                                                  │
│  2. Vector Similarity Search                                    │
│     • Semantic matching on descriptions                         │
│     • Temperament-based pet matching                            │
│     • Hybrid: keyword + vector                                  │
│                                                                  │
│  3. Filtered Search                                             │
│     • By type (vet, shelter, pet)                               │
│     • By attributes (size, age, breed)                          │
│     • By status (available, urgent)                             │
│                                                                  │
│  4. Aggregation Queries                                         │
│     • Count by shelter                                          │
│     • Stats by age group                                        │
│     • Geographic distribution                                   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 3. Component Specifications

### 3.1 Elastic Agent Builder

**Role**: Conversational orchestration layer

**Configuration**:
```yaml
agent:
  name: "Bengaluru Pet Rescue Assistant"
  version: "1.0"
  model_provider: "aws_bedrock"
  model: "anthropic.claude-3-5-sonnet-20241022-v2:0"
  
  personality:
    tone: "compassionate, efficient, action-oriented"
    response_style: "concise in emergencies, detailed for adoption"
    constraints:
      - "Always ask for location in emergencies"
      - "Provide phone numbers and addresses"
      - "Include next steps in every response"
      - "Cite sources (shelter/clinic names)"
  
  context_window: 8000
  max_response_tokens: 1024
  temperature: 0.7
  
  tools:
    - find_emergency_vets
    - search_adoptable_pets
    - find_rescuers
    - get_shelter_info
    - semantic_pet_match
  
  data_sources:
    - type: "elasticsearch"
      index: "bengaluru-pet-rescue"
      connection: "${ES_ENDPOINT}"
      auth: "api_key"
```

**Tool Definitions**:

```json
{
  "tools": [
    {
      "name": "find_emergency_vets",
      "description": "Find 24x7 veterinary clinics near a location",
      "parameters": {
        "latitude": "float",
        "longitude": "float",
        "radius_km": "integer (default: 10)"
      },
      "implementation": {
        "type": "elasticsearch_query",
        "query_template": "emergency_vet_geo_search.json"
      }
    },
    {
      "name": "search_adoptable_pets",
      "description": "Search pets by type, size, age, temperament",
      "parameters": {
        "animal_type": "string (dog|cat)",
        "size": "string (small|medium|large)",
        "age_category": "string (puppy|adult|senior)",
        "temperament": "string[]"
      },
      "implementation": {
        "type": "elasticsearch_query",
        "query_template": "pet_filtered_search.json"
      }
    },
    {
      "name": "semantic_pet_match",
      "description": "Find pets matching natural language description",
      "parameters": {
        "description": "string"
      },
      "implementation": {
        "type": "elasticsearch_query",
        "query_template": "semantic_pet_search.json",
        "embedding_model": "jina-embeddings-v2"
      }
    }
  ]
}
```

### 3.2 Elasticsearch Cluster

**Cluster Configuration**:
```yaml
cluster:
  name: "my-elasticsearch-project-d2fdd3"
  version: "8.x"
  region: "us-east-1"
  deployment: "elastic-cloud"
  
  nodes:
    data: 1
    ml: 0 # Inference done via EIS
  
  resources:
    heap_size: "2GB"
    disk: "10GB"
    
  features:
    - geo_spatial_search
    - vector_search
    - aggregations
    - inference_service (Jina embeddings)
```

**Index Schema**:
```json
{
  "bengaluru-pet-rescue": {
    "settings": {
      "number_of_shards": 1,
      "number_of_replicas": 0,
      "refresh_interval": "5s",
      "analysis": {
        "analyzer": {
          "pet_analyzer": {
            "type": "standard",
            "stopwords": ["the", "a", "an"]
          }
        }
      }
    },
    "mappings": {
      "properties": {
        "id": { "type": "keyword" },
        "type": { 
          "type": "keyword",
          "enum": [
            "veterinary_clinic",
            "animal_shelter", 
            "adoptable_pet",
            "rescue_volunteer",
            "emergency_resource"
          ]
        },
        "name": {
          "type": "text",
          "fields": {
            "keyword": { "type": "keyword" }
          }
        },
        "description": {
          "type": "text",
          "analyzer": "pet_analyzer"
        },
        "description_embedding": {
          "type": "dense_vector",
          "dims": 768,
          "index": true,
          "similarity": "cosine"
        },
        "location": {
          "properties": {
            "lat": { "type": "float" },
            "lon": { "type": "float" },
            "geo_point": { 
              "type": "geo_point",
              "ignore_malformed": false
            },
            "address": { "type": "text" },
            "area": { 
              "type": "keyword",
              "normalizer": "lowercase"
            }
          }
        },
        "contact": {
          "properties": {
            "phone": { 
              "type": "keyword",
              "normalizer": "phone_normalizer"
            },
            "whatsapp": { "type": "keyword" },
            "email": { 
              "type": "keyword",
              "normalizer": "lowercase"
            },
            "website": { "type": "keyword" }
          }
        },
        "emergency_available": { 
          "type": "boolean",
          "null_value": false
        },
        "hours": { "type": "text" },
        "services": { 
          "type": "keyword",
          "fields": {
            "text": { "type": "text" }
          }
        },
        "rating": { 
          "type": "float",
          "coerce": true
        },
        
        // Pet-specific fields
        "animal_type": { "type": "keyword" },
        "breed": { 
          "type": "keyword",
          "fields": {
            "text": { "type": "text" }
          }
        },
        "age_years": { "type": "integer" },
        "age_category": { 
          "type": "keyword",
          "enum": ["puppy", "adult", "senior"]
        },
        "gender": { "type": "keyword" },
        "size": { "type": "keyword" },
        "temperament": { 
          "type": "keyword",
          "fields": {
            "text": { "type": "text" }
          }
        },
        "medical_status": {
          "properties": {
            "vaccinated": { "type": "boolean" },
            "sterilized": { "type": "boolean" },
            "health": { "type": "keyword" },
            "special_needs": { "type": "text" }
          }
        },
        "urgent": { "type": "boolean" },
        "urgent_reason": { "type": "text" },
        
        // Metadata
        "created_at": { 
          "type": "date",
          "format": "strict_date_optional_time"
        },
        "updated_at": { "type": "date" },
        "source": { "type": "keyword" },
        "verified": { "type": "boolean" }
      }
    }
  }
}
```

### 3.3 AWS Bedrock Integration

**Model Configuration**:
```yaml
bedrock:
  region: "us-east-1"
  model_id: "anthropic.claude-3-5-sonnet-20241022-v2:0"
  
  inference_config:
    max_tokens: 1024
    temperature: 0.7
    top_p: 0.9
    top_k: 250
    stop_sequences: []
  
  system_prompt: |
    You are a compassionate pet rescue coordinator for Bengaluru.
    
    RESPONSE GUIDELINES:
    1. In emergencies, lead with nearest options and contact info
    2. For adoption, ask about lifestyle if not provided
    3. Always cite sources (clinic/shelter names)
    4. Include actionable next steps
    5. Use emojis sparingly: 📞 for phone, 📍 for location, ⚕️ for medical
    
    FORMATTING:
    - Bold important names: **Cessna Lifeline**
    - Use line breaks for readability
    - Phone numbers: +91-XX-XXXX-XXXX format
    - Distances: X.X km
    
    CONSTRAINTS:
    - Never fabricate contact information
    - Don't recommend if no suitable match exists
    - Acknowledge uncertainty when appropriate
  
  authentication:
    type: "iam_role" # or "access_key" for hackathon
    access_key_id: "${AWS_ACCESS_KEY_ID}"
    secret_access_key: "${AWS_SECRET_ACCESS_KEY}"
    session_token: "${AWS_SESSION_TOKEN}"
```

**Request/Response Format**:

Request to Bedrock:
```json
{
  "anthropic_version": "bedrock-2023-05-31",
  "max_tokens": 1024,
  "temperature": 0.7,
  "system": "You are a compassionate pet rescue coordinator...",
  "messages": [
    {
      "role": "user",
      "content": "I found an injured dog near Koramangala"
    },
    {
      "role": "assistant",
      "content": "I'll help you find emergency care. Let me search for 24x7 vets near Koramangala."
    },
    {
      "role": "user", 
      "content": "tool_result: {\"vets\": [{\"name\": \"Cessna Lifeline\", ...}]}"
    }
  ]
}
```

Response from Bedrock:
```json
{
  "content": [
    {
      "type": "text",
      "text": "I understand this is urgent. Here are the nearest 24x7 emergency vets:\n\n1. **Cessna Lifeline Veterinary Hospital** (4.2 km - closest)\n   📞 Call NOW: +91-80-4151-5555..."
    }
  ],
  "stop_reason": "end_turn",
  "usage": {
    "input_tokens": 256,
    "output_tokens": 189
  }
}
```

### 3.4 Data Ingestion Pipeline

**Elastic Open Crawler Configuration**:
```yaml
crawler:
  name: "bangalore-pet-rescue-crawler"
  
  sources:
    - url: "http://www.cupabangalore.org/"
      crawl_rules:
        - path: "/adoption/*"
        - path: "/contact"
        max_depth: 2
        respect_robots_txt: true
        rate_limit: 1 # request per second
        
    - url: "https://www.charliessanctuary.com/"
      crawl_rules:
        - path: "/animals"
        max_depth: 1
        
  extraction:
    selectors:
      name: "h1, .pet-name, .title"
      description: ".description, .bio, p"
      contact: ".contact, .phone"
      
  schedule:
    frequency: "daily"
    time: "02:00" # 2 AM IST
    
  output:
    destination: "bengaluru-pet-rescue"
    format: "json"
    transformation: "crawler_to_index.py"
```

**Data Quality Pipeline**:
```python
# data_quality_pipeline.py

from typing import Dict, List
import re
from geopy.geocoders import Nominatim

class DataQualityPipeline:
    def __init__(self):
        self.geocoder = Nominatim(user_agent="bengaluru-pet-rescue")
        
    def process(self, raw_data: Dict) -> Dict:
        """Main processing pipeline"""
        data = self.deduplicate(raw_data)
        data = self.normalize_phone(data)
        data = self.geocode_address(data)
        data = self.validate_coordinates(data)
        data = self.tag_area(data)
        data = self.add_metadata(data)
        return data
        
    def normalize_phone(self, data: Dict) -> Dict:
        """Normalize to +91-XX-XXXX-XXXX"""
        if 'contact' in data and 'phone' in data['contact']:
            phone = data['contact']['phone']
            # Remove all non-digits
            digits = re.sub(r'\D', '', phone)
            # Format
            if len(digits) == 10:
                formatted = f"+91-{digits[:2]}-{digits[2:6]}-{digits[6:]}"
                data['contact']['phone'] = formatted
        return data
        
    def geocode_address(self, data: Dict) -> Dict:
        """Convert address to lat/lon"""
        if 'location' in data and 'address' in data['location']:
            address = data['location']['address'] + ", Bangalore, India"
            try:
                location = self.geocoder.geocode(address)
                if location:
                    data['location']['lat'] = location.latitude
                    data['location']['lon'] = location.longitude
                    data['location']['geo_point'] = {
                        'lat': location.latitude,
                        'lon': location.longitude
                    }
            except Exception as e:
                print(f"Geocoding failed for {address}: {e}")
        return data
        
    def validate_coordinates(self, data: Dict) -> Dict:
        """Ensure coordinates are in Bangalore bounds"""
        BANGALORE_BOUNDS = {
            'lat_min': 12.7, 'lat_max': 13.2,
            'lon_min': 77.3, 'lon_max': 77.9
        }
        
        if 'location' in data:
            lat = data['location'].get('lat')
            lon = data['location'].get('lon')
            
            if lat and lon:
                if not (BANGALORE_BOUNDS['lat_min'] <= lat <= BANGALORE_BOUNDS['lat_max'] and
                       BANGALORE_BOUNDS['lon_min'] <= lon <= BANGALORE_BOUNDS['lon_max']):
                    print(f"Warning: Coordinates outside Bangalore: {lat}, {lon}")
                    data['verified'] = False
        return data
        
    def tag_area(self, data: Dict) -> Dict:
        """Extract neighborhood/area from address"""
        KNOWN_AREAS = [
            'Koramangala', 'Indiranagar', 'Whitefield', 'Jayanagar',
            'HSR Layout', 'BTM Layout', 'Marathahalli', 'Yelahanka',
            'Hebbal', 'Hennur', 'Sarjapura', 'Electronic City'
        ]
        
        if 'location' in data and 'address' in data['location']:
            address = data['location']['address']
            for area in KNOWN_AREAS:
                if area.lower() in address.lower():
                    data['location']['area'] = area
                    break
        return data
        
    def add_metadata(self, data: Dict) -> Dict:
        """Add processing metadata"""
        from datetime import datetime
        data['updated_at'] = datetime.utcnow().isoformat()
        data['source'] = data.get('source', 'manual')
        return data
```

---

## 4. Data Model

### 4.1 Entity Relationship Diagram

```
┌─────────────────────────┐
│  VETERINARY_CLINIC      │
├─────────────────────────┤
│ + id: string (PK)       │
│ + name: string          │
│ + description: text     │
│ + location: Location    │◄─────┐
│ + contact: Contact      │      │
│ + hours: string         │      │
│ + services: string[]    │      │ (geo-spatial
│ + emergency: boolean    │      │  relationship)
│ + rating: float         │      │
└─────────────────────────┘      │
                                 │
┌─────────────────────────┐      │
│  ANIMAL_SHELTER         │      │
├─────────────────────────┤      │
│ + id: string (PK)       │      │
│ + name: string          │      │
│ + description: text     │      │
│ + location: Location    │◄─────┤
│ + contact: Contact      │      │
│ + capacity: string      │      │
│ + services: string[]    │      │
│ + urgent_needs: string[]│      │
└────────┬────────────────┘      │
         │                       │
         │ 1:N                   │
         │                       │
         ▼                       │
┌─────────────────────────┐      │
│  ADOPTABLE_PET          │      │
├─────────────────────────┤      │
│ + id: string (PK)       │      │
│ + name: string          │      │
│ + animal_type: enum     │      │
│ + breed: string         │      │
│ + age: integer          │      │
│ + age_category: enum    │      │
│ + size: enum            │      │
│ + temperament: string[] │      │
│ + description: text     │      │
│ + description_emb: vec  │──────┤ (vector
│ + medical: MedicalInfo  │      │  similarity)
│ + shelter_id: string FK │      │
│ + location: Location    │◄─────┤
│ + urgent: boolean       │      │
└─────────────────────────┘      │
                                 │
┌─────────────────────────┐      │
│  RESCUE_VOLUNTEER       │      │
├─────────────────────────┤      │
│ + id: string (PK)       │      │
│ + name: string          │      │
│ + service_areas: str[]  │      │
│ + location: Location    │◄─────┤
│ + contact: Contact      │      │
│ + availability: string  │      │
│ + specialization: str   │      │
│ + equipment: string[]   │      │
└─────────────────────────┘      │
                                 │
┌─────────────────────────┐      │
│  EMERGENCY_RESOURCE     │      │
├─────────────────────────┤      │
│ + id: string (PK)       │      │
│ + name: string          │      │
│ + description: text     │      │
│ + contact: Contact      │      │
│ + coverage: string      │      │
│ + services: string[]    │      │
│ + hours: string         │      │
└─────────────────────────┘      │
                                 │
         COMMON OBJECTS          │
                                 │
┌─────────────────────────┐      │
│  Location               │◄─────┘
├─────────────────────────┤
│ + lat: float            │
│ + lon: float            │
│ + geo_point: GeoPoint   │
│ + address: string       │
│ + area: string          │
└─────────────────────────┘

┌─────────────────────────┐
│  Contact                │
├─────────────────────────┤
│ + phone: string         │
│ + whatsapp: string      │
│ + email: string         │
│ + website: string       │
│ + helpline: string      │
└─────────────────────────┘

┌─────────────────────────┐
│  MedicalStatus          │
├─────────────────────────┤
│ + vaccinated: boolean   │
│ + sterilized: boolean   │
│ + health: enum          │
│ + special_needs: text   │
└─────────────────────────┘
```

### 4.2 Sample Documents

**Veterinary Clinic**:
```json
{
  "id": "vet-001",
  "type": "veterinary_clinic",
  "name": "Cessna Lifeline Veterinary Hospital",
  "description": "24x7 emergency veterinary hospital with ambulance service, surgical facilities, and ICU. Expert in trauma care and critical cases.",
  "description_embedding": [0.234, -0.891, 0.456, ...], // 768 dims
  "location": {
    "lat": 12.9352,
    "lon": 77.6245,
    "geo_point": { "lat": 12.9352, "lon": 77.6245 },
    "address": "16th Main Rd, Koramangala 6th Block, Bengaluru, Karnataka 560095",
    "area": "Koramangala"
  },
  "contact": {
    "phone": "+91-80-4151-5555",
    "whatsapp": "+91-98860-12345",
    "email": "emergency@cessnalifeline.com"
  },
  "hours": "24x7",
  "services": ["emergency", "surgery", "icu", "ambulance", "imaging"],
  "emergency_available": true,
  "languages": ["English", "Kannada", "Hindi"],
  "rating": 4.7,
  "created_at": "2025-05-01T10:00:00Z",
  "updated_at": "2025-05-09T06:00:00Z",
  "source": "manual",
  "verified": true
}
```

**Adoptable Pet**:
```json
{
  "id": "pet-001",
  "type": "adoptable_pet",
  "name": "Bruno",
  "animal_type": "dog",
  "breed": "Indian Pariah (Indie)",
  "age_years": 3,
  "age_category": "adult",
  "gender": "male",
  "size": "medium",
  "description": "Calm and gentle indie dog. House-trained, great with kids, and very loyal. Perfect for families or individuals.",
  "description_embedding": [0.123, 0.456, -0.789, ...],
  "temperament": ["calm", "friendly", "loyal", "good_with_children"],
  "medical_status": {
    "vaccinated": true,
    "sterilized": true,
    "health": "excellent",
    "special_needs": false
  },
  "shelter_id": "shelter-001",
  "shelter_name": "CUPA",
  "location": {
    "lat": 12.9539,
    "lon": 77.6354,
    "geo_point": { "lat": 12.9539, "lon": 77.6354 },
    "area": "Sarjapura Road"
  },
  "adoption_fee": "Rs. 1500",
  "contact": "+91-80-2658-5858",
  "available_since": "2025-03-15T00:00:00Z",
  "ideal_home": "Family with space, regular walks needed",
  "urgent": false,
  "created_at": "2025-03-15T00:00:00Z",
  "updated_at": "2025-05-09T06:00:00Z",
  "source": "cupa_website",
  "verified": true
}
```

---

## 5. API Specifications

### 5.1 Elasticsearch Query APIs

**Emergency Vet Geo-Search**:
```http
POST /bengaluru-pet-rescue/_search
Content-Type: application/json

{
  "query": {
    "bool": {
      "must": [
        { "term": { "type": "veterinary_clinic" } },
        { "term": { "emergency_available": true } }
      ],
      "filter": {
        "geo_distance": {
          "distance": "10km",
          "location.geo_point": {
            "lat": 12.9352,
            "lon": 77.6245
          }
        }
      }
    }
  },
  "sort": [
    {
      "_geo_distance": {
        "location.geo_point": {
          "lat": 12.9352,
          "lon": 77.6245
        },
        "order": "asc",
        "unit": "km",
        "distance_type": "arc"
      }
    }
  ],
  "size": 5,
  "_source": [
    "name", "location", "contact", "hours", 
    "services", "rating"
  ]
}
```

Response:
```json
{
  "took": 12,
  "hits": {
    "total": { "value": 3 },
    "hits": [
      {
        "_id": "vet-001",
        "_score": null,
        "_source": {
          "name": "Cessna Lifeline Veterinary Hospital",
          "location": { ... },
          "contact": { ... }
        },
        "sort": [4.2] // distance in km
      }
    ]
  }
}
```

**Semantic Pet Search**:
```http
POST /bengaluru-pet-rescue/_search
Content-Type: application/json

{
  "query": {
    "script_score": {
      "query": {
        "bool": {
          "must": [
            { "term": { "type": "adoptable_pet" } }
          ]
        }
      },
      "script": {
        "source": "cosineSimilarity(params.query_vector, 'description_embedding') + 1.0",
        "params": {
          "query_vector": [0.234, -0.891, ...] // from user query embedding
        }
      }
    }
  },
  "size": 5
}
```

**Filtered Pet Search**:
```http
POST /bengaluru-pet-rescue/_search
Content-Type: application/json

{
  "query": {
    "bool": {
      "must": [
        { "term": { "type": "adoptable_pet" } },
        { "term": { "animal_type": "dog" } },
        { "term": { "size": "medium" } }
      ],
      "should": [
        { "term": { "temperament": "calm" } },
        { "match": { "description": "family friendly" } }
      ],
      "minimum_should_match": 1
    }
  },
  "sort": [
    { "_score": "desc" },
    { "age_years": "asc" }
  ]
}
```

### 5.2 AWS Bedrock API

**Invoke Model**:
```http
POST /model/anthropic.claude-3-5-sonnet-20241022-v2:0/invoke
Host: bedrock-runtime.us-east-1.amazonaws.com
Content-Type: application/json
X-Amz-Date: 20250509T120000Z
Authorization: AWS4-HMAC-SHA256 ...

{
  "anthropic_version": "bedrock-2023-05-31",
  "max_tokens": 1024,
  "temperature": 0.7,
  "system": "You are a compassionate pet rescue coordinator...",
  "messages": [
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "Format these vet results for emergency response..."
        },
        {
          "type": "tool_result",
          "tool_use_id": "search_vets",
          "content": "[{\"name\": \"Cessna Lifeline\", ...}]"
        }
      ]
    }
  ]
}
```

Response:
```json
{
  "id": "msg_01ABC123",
  "type": "message",
  "role": "assistant",
  "content": [
    {
      "type": "text",
      "text": "I understand this is urgent. Here are the nearest 24x7 emergency vets:\n\n1. **Cessna Lifeline**..."
    }
  ],
  "model": "claude-3-5-sonnet-20241022",
  "stop_reason": "end_turn",
  "usage": {
    "input_tokens": 256,
    "output_tokens": 189
  }
}
```

### 5.3 Google Maps Geocoding API

**Geocode Address**:
```http
GET https://maps.googleapis.com/maps/api/geocode/json
  ?address=Koramangala,Bangalore,India
  &key=YOUR_API_KEY
```

Response:
```json
{
  "results": [
    {
      "formatted_address": "Koramangala, Bengaluru, Karnataka, India",
      "geometry": {
        "location": {
          "lat": 12.9352,
          "lng": 77.6245
        },
        "location_type": "APPROXIMATE"
      }
    }
  ],
  "status": "OK"
}
```

---

## 6. User Flows

### 6.1 Emergency Vet Search Flow

```
┌────────────┐
│   USER     │
└─────┬──────┘
      │
      │ 1. "I found an injured dog near Koramangala"
      ▼
┌──────────────────────────┐
│  AGENT BUILDER           │
│  Intent: EMERGENCY       │
│  Entity: location        │
└─────┬────────────────────┘
      │
      │ 2. Extract "Koramangala"
      ▼
┌──────────────────────────┐
│  GEOCODING SERVICE       │
│  Koramangala → lat/lon   │
└─────┬────────────────────┘
      │
      │ 3. {lat: 12.9352, lon: 77.6245}
      ▼
┌──────────────────────────┐
│  ELASTICSEARCH           │
│  Geo-search:             │
│  - type: vet_clinic      │
│  - emergency: true       │
│  - distance < 10km       │
│  - sort by distance      │
└─────┬────────────────────┘
      │
      │ 4. [3 vet records]
      ▼
┌──────────────────────────┐
│  AWS BEDROCK (Claude)    │
│  Prompt:                 │
│  "Format emergency vets  │
│   for injured dog.       │
│   Prioritize urgency."   │
└─────┬────────────────────┘
      │
      │ 5. Formatted response
      ▼
┌──────────────────────────┐
│  AGENT BUILDER           │
│  Add:                    │
│  - Call buttons          │
│  - Map links             │
│  - Next steps            │
└─────┬────────────────────┘
      │
      │ 6. Final response
      ▼
┌────────────┐
│   USER     │
│ "Here are  │
│  3 vets... │
│  Call NOW: │
│  +91-..."  │
└────────────┘
```

**Detailed Steps**:

1. **User Input**: Natural language query with urgency and location
2. **Intent Recognition**: Agent Builder classifies as EMERGENCY, extracts location entity
3. **Geocoding**: Convert "Koramangala" to coordinates
4. **Geo-Search**: Query Elasticsearch for nearby 24x7 vets
5. **LLM Formatting**: Bedrock structures results with empathy and actionability
6. **Response Enhancement**: Add clickable buttons, maps
7. **Delivery**: User receives actionable guidance

**Error Handling**:
- No location provided → Ask "Where are you located?"
- Geocoding fails → Use fuzzy area matching
- No vets found → Expand radius to 20km, suggest emergency helpline
- Bedrock timeout → Return raw results with basic formatting

### 6.2 Adoption Matching Flow

```
┌────────────┐
│   USER     │
└─────┬──────┘
      │
      │ "I want a calm dog for my apartment"
      ▼
┌──────────────────────────┐
│  AGENT BUILDER           │
│  Intent: ADOPTION        │
│  Entities:               │
│  - temperament: calm     │
│  - home: apartment       │
└─────┬────────────────────┘
      │
      │ Missing: size, age, activity level
      ▼
┌──────────────────────────┐
│  CLARIFICATION           │
│  "What size dog?         │
│   Are you active?"       │
└─────┬────────────────────┘
      │
      │ "Medium size, I work from home"
      ▼
┌──────────────────────────┐
│  UPDATED PROFILE         │
│  - size: medium          │
│  - temperament: calm     │
│  - activity: low         │
│  - home: apartment       │
└─────┬────────────────────┘
      │
      │ Two search strategies:
      ├─────────────────────┬──────────────────────┐
      │                     │                      │
      ▼                     ▼                      ▼
┌─────────────┐    ┌──────────────┐    ┌─────────────┐
│ FILTERED    │    │ SEMANTIC     │    │ HYBRID      │
│ SEARCH      │    │ SEARCH       │    │ SEARCH      │
│             │    │              │    │             │
│ size=medium │    │ "calm dog    │    │ Combine     │
│ temperament │    │  for quiet   │    │ both        │
│ =calm       │    │  home"       │    │ strategies  │
└─────┬───────┘    └──────┬───────┘    └─────┬───────┘
      │                   │                    │
      └───────────────────┴────────────────────┘
                          │
                          ▼
              ┌────────────────────┐
              │ MERGE & RANK       │
              │ - Exact matches    │
              │ - Semantic matches │
              │ - Boost: urgent    │
              └────────┬───────────┘
                       │
                       ▼
              ┌────────────────────┐
              │ AWS BEDROCK        │
              │ Create profiles:   │
              │ "Bruno - perfect   │
              │  because..."       │
              └────────┬───────────┘
                       │
                       ▼
                  ┌────────┐
                  │  USER  │
                  │ "Meet  │
                  │ Bruno, │
                  │ a calm │
                  │ indie" │
                  └────────┘
```

### 6.3 Resource Discovery Flow

```
┌────────────┐
│   USER     │
└─────┬──────┘
      │
      │ "Which shelter needs help?"
      ▼
┌──────────────────────────┐
│  AGENT BUILDER           │
│  Intent: RESOURCE_INFO   │
└─────┬────────────────────┘
      │
      ▼
┌──────────────────────────┐
│  ELASTICSEARCH           │
│  Query:                  │
│  - type: animal_shelter  │
│  - get: urgent_needs     │
└─────┬────────────────────┘
      │
      │ [CUPA, Charlie's records]
      ▼
┌──────────────────────────┐
│  AWS BEDROCK             │
│  Prompt:                 │
│  "Summarize shelter      │
│   needs prioritizing     │
│   urgency"               │
└─────┬────────────────────┘
      │
      │ Formatted summary
      ▼
┌────────────┐
│   USER     │
│ "CUPA needs│
│  foster    │
│  homes..." │
└────────────┘
```

---

## 7. Integration Points

### 7.1 External Services

**Google Maps API**:
- **Purpose**: Geocoding addresses, getting directions
- **Integration**: REST API calls from data pipeline
- **Authentication**: API key
- **Rate Limits**: 40,000 requests/month (free tier)

**JustDial API** (Optional):
- **Purpose**: Vet directory data
- **Integration**: REST API or web scraping
- **Data**: Clinic names, addresses, phone numbers

**WhatsApp Business API** (Future):
- **Purpose**: Send alerts, enable chat interface
- **Integration**: Twilio/MessageBird
- **Use cases**: Emergency notifications, adoption updates

### 7.2 Internal Service Communication

**Agent Builder ↔ Elasticsearch**:
```
Protocol: HTTPS
Authentication: API Key
Format: JSON
Latency: <100ms (P95)
```

**Agent Builder ↔ Bedrock**:
```
Protocol: HTTPS (AWS Signature V4)
Authentication: IAM Role / Access Keys
Format: JSON
Latency: 2-5 seconds (LLM inference)
Timeout: 30 seconds
Retry: 3 attempts with exponential backoff
```

**Data Pipeline ↔ Elasticsearch**:
```
Protocol: HTTPS
Method: Bulk API (_bulk endpoint)
Batch Size: 100 documents
Refresh: Immediate for demo, async for production
```

---

## 8. Security & Privacy

### 8.1 Data Security

**Elasticsearch Security**:
```yaml
security:
  authentication:
    type: "api_key"
    rotation: "90 days"
    
  authorization:
    roles:
      - name: "agent_reader"
        indices:
          - names: ["bengaluru-pet-rescue"]
            privileges: ["read"]
            
      - name: "pipeline_writer"
        indices:
          - names: ["bengaluru-pet-rescue"]
            privileges: ["write", "create_index"]
  
  encryption:
    at_rest: true # Elastic Cloud default
    in_transit: "TLS 1.3"
    
  audit_logging:
    enabled: true
    events: ["authentication", "access_denied"]
```

**AWS Bedrock Security**:
```yaml
security:
  data_residency: "us-east-1"
  
  data_handling:
    logs: "No conversation logs stored by AWS"
    training: "User data not used for model training"
    
  access_control:
    iam_policy:
      Version: "2012-10-17"
      Statement:
        - Effect: "Allow"
          Action: "bedrock:InvokeModel"
          Resource: "arn:aws:bedrock:us-east-1::foundation-model/anthropic.claude-*"
          Condition:
            IpAddress:
              aws:SourceIp: "YOUR_IP_RANGE"
```

### 8.2 Privacy Considerations

**Personal Data Handling**:
- **Contact Information**: Phone numbers indexed but not exposed via public API
- **Location Data**: Only area-level granularity exposed (e.g., "Koramangala"), not precise coordinates
- **User Queries**: Not logged persistently (Agent Builder session-only)

**Data Anonymization**:
```python
def anonymize_for_analytics(record):
    """Remove PII before logging"""
    return {
        'type': record['type'],
        'area': record['location']['area'],
        'timestamp': datetime.utcnow(),
        # Phone, email, precise lat/lon excluded
    }
```

**Compliance**:
- **GDPR**: Right to erasure (delete documents by ID)
- **Data Retention**: User query history retained for 7 days only
- **Consent**: Public data only (no scraping of private groups)

---

## 9. Scalability Considerations

### 9.1 Current Architecture Limits

**Elasticsearch (Hackathon Config)**:
- **Documents**: 100-500 (comfortable)
- **Concurrent Queries**: 10-20 QPS
- **Storage**: 10 GB
- **Geo-queries**: <100ms latency

**AWS Bedrock**:
- **Concurrent Requests**: 10 (default quota)
- **Throughput**: ~2-5 requests/second
- **Rate Limits**: Can request quota increase

### 9.2 Production Scaling Strategy

**Horizontal Scaling (Elasticsearch)**:
```yaml
production_config:
  nodes:
    data: 3 # Up from 1
    ml: 1 # For inference
    
  resources:
    heap_per_node: "8 GB"
    disk_per_node: "100 GB"
    
  index_settings:
    shards: 3 # Distribute load
    replicas: 1 # Fault tolerance
    
  expected_capacity:
    documents: 10,000+
    qps: 100
    latency_p95: "<50ms"
```

**Caching Layer**:
```
┌─────────┐       ┌───────────┐       ┌─────────────┐
│  Agent  │──────►│   Redis   │──────►│Elasticsearch│
│ Builder │       │   Cache   │       │   Cluster   │
└─────────┘       └───────────┘       └─────────────┘
                  TTL: 5 minutes
                  Hit Rate: 60-70%
                  
Cached Queries:
- Popular areas ("vets in Koramangala")
- Static shelter info
- Aggregations (pets by type)
```

**CDN for Static Assets**:
```
User → CloudFront → S3 → Pet Images, Maps
```

---

## 10. Deployment Strategy

### 10.1 Hackathon Deployment

**Environment**:
```yaml
environment: "hackathon"
deployment_target: "elastic_cloud"

services:
  elasticsearch:
    url: "https://my-elasticsearch-project-d2fdd3.es.us-east-1.aws.elastic.cloud"
    tier: "free"
    
  agent_builder:
    platform: "elastic_cloud"
    integrated: true
    
  bedrock:
    region: "us-east-1"
    credentials: "workshop_temporary"

infrastructure:
  provisioning: "manual"
  configuration: "kibana_ui"
  monitoring: "kibana_dashboard"
```

**Deployment Steps**:
1. Create Elasticsearch index via Kibana
2. Upload sample data (bulk API or UI)
3. Configure Agent Builder in Elastic UI
4. Connect Bedrock with AWS workshop credentials
5. Test via Agent Builder test interface
6. Share agent URL for demo

### 10.2 Production Deployment

**Infrastructure as Code (Terraform)**:
```hcl
# main.tf

provider "elastic" {
  cloud_id  = var.elastic_cloud_id
  api_key   = var.elastic_api_key
}

resource "elastic_deployment" "pet_rescue" {
  name   = "bengaluru-pet-rescue-prod"
  region = "us-east-1"
  
  elasticsearch {
    topology {
      size        = "8g"
      zone_count  = 2
    }
  }
  
  kibana {
    topology {
      size = "2g"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

# Bedrock access
resource "aws_iam_role" "bedrock_agent" {
  name = "pet-rescue-bedrock-role"
  
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action = "sts:AssumeRole"
      Effect = "Allow"
      Principal = {
        Service = "bedrock.amazonaws.com"
      }
    }]
  })
}

resource "aws_iam_role_policy" "bedrock_invoke" {
  role = aws_iam_role.bedrock_agent.id
  
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect = "Allow"
      Action = "bedrock:InvokeModel"
      Resource = "arn:aws:bedrock:us-east-1::foundation-model/anthropic.claude-*"
    }]
  })
}
```

**CI/CD Pipeline (GitHub Actions)**:
```yaml
# .github/workflows/deploy.yml

name: Deploy Pet Rescue Agent

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v2
      
      - name: Update Elasticsearch Mappings
        run: |
          curl -X PUT "${{ secrets.ES_ENDPOINT }}/bengaluru-pet-rescue" \
            -H "Authorization: ApiKey ${{ secrets.ES_API_KEY }}" \
            -H "Content-Type: application/json" \
            -d @index_mapping.json
      
      - name: Upload Data
        run: |
          python scripts/bulk_upload.py \
            --endpoint ${{ secrets.ES_ENDPOINT }} \
            --api-key ${{ secrets.ES_API_KEY }} \
            --data-file data/current.json
      
      - name: Update Agent Config
        run: |
          curl -X POST "${{ secrets.AGENT_BUILDER_URL }}/api/agents/update" \
            -H "Authorization: Bearer ${{ secrets.AGENT_TOKEN }}" \
            -d @agent_config.json
      
      - name: Run Tests
        run: |
          pytest tests/ --es-endpoint=${{ secrets.ES_ENDPOINT }}
```

---

## 11. Monitoring & Observability

### 11.1 Key Metrics

**Application Metrics**:
```yaml
metrics:
  query_latency:
    p50: 100ms
    p95: 500ms
    p99: 2000ms
    
  query_success_rate:
    target: 99.5%
    alert_threshold: 95%
    
  search_relevance:
    mrr: 0.85 # Mean Reciprocal Rank
    ndcg: 0.90 # Normalized Discounted Cumulative Gain
    
  adoption_conversion:
    shelter_visits: "track click-throughs"
    successful_adoptions: "manual survey"
```

**Infrastructure Metrics**:
```yaml
elasticsearch:
  - jvm_heap_usage (alert > 85%)
  - disk_usage (alert > 80%)
  - search_latency
  - indexing_rate
  - rejected_requests
  
bedrock:
  - invocation_count
  - throttled_requests
  - model_latency
  - token_usage
  - error_rate
```

### 11.2 Logging Strategy

**Structured Logging**:
```python
import logging
import json

logger = logging.getLogger("pet_rescue")

def log_query(user_input, intent, results_count, latency_ms):
    logger.info(json.dumps({
        "event": "query_executed",
        "timestamp": datetime.utcnow().isoformat(),
        "user_input": anonymize(user_input),
        "intent": intent,
        "results_count": results_count,
        "latency_ms": latency_ms,
        "source": "agent_builder"
    }))

def log_error(error_type, error_message, context):
    logger.error(json.dumps({
        "event": "error",
        "timestamp": datetime.utcnow().isoformat(),
        "error_type": error_type,
        "error_message": error_message,
        "context": context
    }))
```

**Log Aggregation**:
```
Elasticsearch Logs → Logstash → Elasticsearch (separate cluster) → Kibana Dashboards
Agent Builder Logs → CloudWatch → Lambda → Elasticsearch
```

### 11.3 Alerting

**Critical Alerts** (PagerDuty):
- Elasticsearch cluster down
- Bedrock API unavailable
- Search error rate > 5%

**Warning Alerts** (Slack):
- Search latency > 2s (P95)
- Disk usage > 80%
- Low search relevance (<0.8 MRR)

**Kibana Watcher Example**:
```json
{
  "trigger": {
    "schedule": { "interval": "5m" }
  },
  "input": {
    "search": {
      "request": {
        "indices": ["logs-*"],
        "body": {
          "query": {
            "bool": {
              "must": [
                { "term": { "event": "query_executed" } },
                { "range": { "latency_ms": { "gte": 2000 } } }
              ],
              "filter": {
                "range": { "@timestamp": { "gte": "now-5m" } }
              }
            }
          }
        }
      }
    }
  },
  "condition": {
    "compare": { "ctx.payload.hits.total": { "gt": 10 } }
  },
  "actions": {
    "notify_slack": {
      "webhook": {
        "url": "https://hooks.slack.com/...",
        "body": "High latency detected: {{ctx.payload.hits.total}} queries over 2s"
      }
    }
  }
}
```

---

## 12. Future Enhancements

### 12.1 Phase 2 Features (Post-Hackathon)

**1. Real-time Availability**:
```yaml
feature: "Live Shelter Capacity"
implementation:
  - API integration with shelter management systems
  - Real-time updates: "CUPA has 2 kennels available"
  - Webhook notifications when capacity changes
  
technical_approach:
  - Elasticsearch Update API
  - WebSocket connection to shelters
  - Cache invalidation on updates
```

**2. WhatsApp Bot**:
```yaml
feature: "WhatsApp Interface"
implementation:
  - Twilio Business API
  - Same backend (Agent Builder)
  - Voice notes supported
  
user_flow:
  - "Hi" → Welcome message
  - "Injured dog Koramangala" → Vet recommendations
  - Share location → Auto-geocode
  - Media: Photo of dog → Image recognition (future)
```

**3. Image Recognition**:
```yaml
feature: "Breed Identification"
implementation:
  - AWS Rekognition Custom Labels
  - Train on Indian breed dataset
  - "What breed is this?" query type
  
integration:
  - User uploads photo
  - Rekognition → "Likely Labrador Retriever (85%)"
  - Agent: "Here are Labrador rescues..."
```

**4. Volunteer Coordination**:
```yaml
feature: "Rescue Dispatch System"
implementation:
  - Real-time volunteer location
  - Case assignment algorithm
  - Mobile app for volunteers
  
technical:
  - Firebase for real-time updates
  - Geo-fencing for area-based alerts
  - Push notifications
```

### 12.2 Advanced AI Features

**1. Predictive Analytics**:
```python
# Predict adoption success probability
from sklearn.ensemble import RandomForestClassifier

features = [
    'pet_age', 'pet_size', 'adopter_experience',
    'home_type', 'activity_match', 'temperament_match'
]

model.predict_proba(features) → 0.85 # 85% success likelihood
```

**2. Sentiment Analysis**:
```python
# Detect urgency and emotion in queries
from transformers import pipeline

sentiment = pipeline("sentiment-analysis")
result = sentiment("Please help, the dog is badly hurt!")
# {'label': 'URGENT', 'score': 0.98}

# Route to priority queue
```

**3. Multi-lingual Support**:
```yaml
languages: ["English", "Kannada", "Hindi", "Tamil"]

implementation:
  - Google Translate API for input
  - Bedrock responds in English
  - Translate response to user's language
  
example:
  Input (Kannada): "ನನಗೆ ನಾಯಿ ಬೇಕು" (I want a dog)
  → Translate → "I want a dog"
  → Agent processes
  → Response in English
  → Translate back → Kannada response
```

### 12.3 Scale & Performance

**1. GraphQL API**:
```graphql
query GetEmergencyVets($location: Location!, $radius: Int!) {
  vets(
    filter: {
      emergency: true
      location: { within: { point: $location, radius: $radius } }
    }
    sort: { distance: ASC }
    limit: 5
  ) {
    name
    location { address, distance }
    contact { phone, whatsapp }
    services
    rating
  }
}
```

**2. Edge Computing**:
```yaml
# Deploy agent to edge locations (CloudFlare Workers)
benefits:
  - <50ms latency globally
  - Reduced Elasticsearch load
  - Cached responses at edge
  
architecture:
  User → CloudFlare Edge → Cache Hit? → Response
                         → Cache Miss → Elasticsearch → Cache → Response
```

**3. Mobile Apps**:
```yaml
platforms: ["iOS", "Android"]

features:
  - Native UI
  - Offline mode (cached vet list)
  - Camera integration (photo upload)
  - Push notifications
  - Location services
  
tech_stack:
  - React Native
  - Shared backend (Agent Builder API)
  - Firebase for notifications
```

---

## 13. Appendices

### Appendix A: Glossary

**Agent Builder**: Elastic's low-code tool for building conversational AI agents
**Bedrock**: AWS's managed service for foundation models (LLMs)
**Dense Vector**: High-dimensional array representing text semantics
**Geo-spatial Search**: Querying based on geographic coordinates
**Inference**: Running a machine learning model to get predictions
**Jina Embeddings**: Text embedding model for semantic search
**MRR**: Mean Reciprocal Rank - relevance metric
**Semantic Search**: Search by meaning, not just keywords
**Vector Similarity**: Mathematical measure of how similar two embeddings are

### Appendix B: Reference Links

**Elastic Documentation**:
- Agent Builder: https://www.elastic.co/guide/en/elasticsearch/reference/current/agent-builder.html
- Geo Queries: https://www.elastic.co/guide/en/elasticsearch/reference/current/geo-queries.html
- Vector Search: https://www.elastic.co/guide/en/elasticsearch/reference/current/dense-vector.html

**AWS Documentation**:
- Bedrock: https://docs.aws.amazon.com/bedrock/
- Claude on Bedrock: https://docs.anthropic.com/claude/docs/claude-on-amazon-bedrock

**Data Sources**:
- CUPA: http://www.cupabangalore.org/
- Charlie's: https://www.charliessanctuary.com/

### Appendix C: Sample Queries

**Example Elasticsearch Queries** included in separate file: `sample_queries.json`
**Example Bedrock Prompts** included in: `bedrock_prompts.md`
**Data Samples** included in: `sample_data.json`

---

## Document Metadata

**Version**: 1.0
**Last Updated**: May 9, 2025
**Author**: Hackathon Team
**Status**: Production Ready
**Classification**: Public

---

**END OF DESIGN DOCUMENT**
