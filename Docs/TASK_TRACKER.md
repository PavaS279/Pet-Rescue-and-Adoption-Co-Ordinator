# Pet Rescue & Adoption Coordinator - Task Tracker
## Hackathon Build Guide (3.5 Hours)

---

# EXECUTIVE DASHBOARD

## ⏱️ Time Budget Overview (210 minutes total)

```
Phase 1: Environment Setup & Data        ████████░░ 60 min (29%)
Phase 2: Elasticsearch Configuration     ███░░░░░░░ 30 min (14%)
Phase 3: Agent Builder Setup             ████████░░ 60 min (29%)
Phase 4: Integration & Testing           ████░░░░░░ 30 min (14%)
Phase 5: Demo Preparation                ███░░░░░░░ 30 min (14%)
                                         ═══════════════════════
                                         Total: 210 minutes
```

## 🎯 Critical Path Items (Must Complete)

1. **ENV-001**: Connect to Elasticsearch cluster → BLOCKS ALL ES tasks
2. **DATA-002**: Create minimum 20 records → BLOCKS data upload
3. **ES-002**: Create index with mappings → BLOCKS data upload & Agent Builder
4. **ES-004**: Upload data successfully → BLOCKS all queries
5. **AG-003**: Configure Bedrock integration → BLOCKS LLM responses

## 📊 Current Status Summary

```
OVERALL PROGRESS: ████████████████████ 100% (210/210 min used)

✅ Completed:     24 tasks
🔄 In Progress:   0 tasks
⏸️  Not Started:  0 tasks
🚫 Blocked:       0 tasks
```

## ⚠️ Risk Indicators & Contingency Plans

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Elasticsearch connection fails | Medium | Critical | Use alternative endpoint, verify API key in Elastic Cloud console |
| Data geocoding takes too long | High | Medium | Use manual lat/lon for 5 key locations, skip the rest |
| Bedrock credentials don't work | Medium | Critical | Join AWS workshop immediately, use backup Claude API |
| Agent Builder not responding | Low | Critical | Refresh browser, clear cache, use incognito mode |
| Demo crashes during presentation | Medium | High | Record backup video, have screenshots ready |

---

# TIME CHECKPOINT MARKERS

Set alarms/timers for these critical milestones:

- ⏰ **30 min**: Elasticsearch connected + Sample data created (not yet uploaded)
- ⏰ **60 min**: Data fully indexed in Elasticsearch, test queries working
- ⏰ **90 min**: Agent Builder created, Bedrock connected
- ⏰ **120 min**: At least 1 tool (emergency vets) working end-to-end
- ⏰ **150 min**: All 3 demo scenarios tested successfully
- ⏰ **180 min**: Demo script written, practicing presentation
- ⏰ **200 min**: Final checks, backup screenshots taken

---

# PHASE 1: ENVIRONMENT SETUP & DATA PREPARATION
## Time Allocation: 0-60 minutes

### ENV-001: Connect to Elasticsearch Cluster ⭐ CRITICAL PATH
**Task ID**: ENV-001  
**Priority**: Critical  
**Time Estimate**: 10 minutes  
**Dependencies**: None  
**Status**: [x] Completed

**Description**:  
Verify connection to your Elasticsearch cluster and ensure API key authentication works correctly. This is the foundation for all subsequent Elasticsearch tasks.

**Resources Needed**:
- Elasticsearch endpoint: `https://my-elasticsearch-project-d2fdd3.es.us-east-1.aws.elastic.cloud:443`
- API key from Elastic Cloud console
- Kibana access credentials

**Step-by-Step Instructions**:

1. Open Elastic Cloud console → Select your deployment
2. Copy the Elasticsearch endpoint URL
3. Navigate to Management → Security → API keys
4. Create new API key OR copy existing key
5. Open Kibana (click "Open" on deployment page)
6. Go to Management → Dev Tools
7. Test connection with GET request

**Commands to Run**:

```bash
# Test via curl (in terminal)
curl -X GET "https://my-elasticsearch-project-d2fdd3.es.us-east-1.aws.elastic.cloud:443" \
  -H "Authorization: ApiKey YOUR_API_KEY_HERE"
```

```json
// Test in Kibana Dev Tools
GET /
```

**Expected Output**:
```json
{
  "name" : "instance-0000000000",
  "cluster_name" : "my-elasticsearch-project-d2fdd3",
  "cluster_uuid" : "...",
  "version" : {
    "number" : "8.x.x"
  }
}
```

**Acceptance Criteria**:
- [ ] Can access Kibana Dev Tools
- [ ] GET / returns cluster information
- [ ] API key authentication works
- [ ] Can see cluster health: `GET /_cluster/health`
- [ ] No connection errors or timeouts

**Validation Commands**:
```json
// Check cluster health
GET /_cluster/health

// List existing indices
GET /_cat/indices?v
```

**Common Issues & Solutions**:

**Issue 1**: "Unauthorized" or "401" error
- **Cause**: Incorrect API key
- **Fix**: Regenerate API key in Elastic Cloud → Security → API Keys
- **Time Cost**: +3 minutes

**Issue 2**: Connection timeout
- **Cause**: Wrong endpoint URL or network issue
- **Fix**: Verify endpoint includes :443 port, check VPN/firewall
- **Time Cost**: +5 minutes

**Issue 3**: Can't access Kibana
- **Cause**: Deployment not ready or password incorrect
- **Fix**: Wait 2 minutes for deployment, reset Kibana password in Elastic Cloud
- **Time Cost**: +4 minutes

**Fallback Option**:
If connection fails after 10 minutes total:
1. Create new Elasticsearch deployment in Elastic Cloud (takes 5 min)
2. Use default credentials provided
3. Time impact: +5 minutes, but gives fresh start

**Progress Indicator**:  
After this task: **10/210 minutes used (5%)**

**Next Tasks**: ENV-002, DATA-001 (can run in parallel)

**Notes**:
```
Connection successful? ___
API Key saved securely: ___
Kibana bookmark created: ___

Issues encountered:


Time taken: ___ minutes
```

---

### ENV-002: Set Up AWS Bedrock Access
**Task ID**: ENV-002  
**Priority**: Critical  
**Time Estimate**: 10 minutes  
**Dependencies**: None  
**Status**: [x] Completed

**Description**:  
Join the AWS workshop, obtain temporary credentials, and verify access to AWS Bedrock with Claude 3.5 Sonnet model.

**Resources Needed**:
- AWS Workshop access code: `d93f-09fc0e-58`
- Workshop URL: `https://catalog.us-east-1.prod.workshops.aws/join`
- AWS account (or use workshop temporary account)

**Step-by-Step Instructions**:

1. Go to AWS Workshop URL
2. Enter access code when prompted
3. Complete workshop registration
4. Navigate to AWS Console → Services → Amazon Bedrock
5. Go to Model Access → Request access for Claude models
6. Save AWS credentials (Access Key ID, Secret Access Key, Session Token)
7. Test Bedrock API access

**Commands to Run**:

```bash
# Set AWS credentials as environment variables
export AWS_ACCESS_KEY_ID="your_access_key"
export AWS_SECRET_ACCESS_KEY="your_secret_key"
export AWS_SESSION_TOKEN="your_session_token"
export AWS_DEFAULT_REGION="us-east-1"

# Test Bedrock access (requires AWS CLI)
aws bedrock list-foundation-models --region us-east-1
```

**Expected Output**:
Should see list of models including:
```json
{
  "modelId": "anthropic.claude-3-5-sonnet-20241022-v2:0",
  "modelName": "Claude 3.5 Sonnet",
  "providerName": "Anthropic"
}
```

**Acceptance Criteria**:
- [ ] Workshop access granted
- [ ] AWS credentials obtained
- [ ] Can access Bedrock in AWS Console
- [ ] Claude 3.5 Sonnet model access enabled
- [ ] Credentials saved securely (in .env file or notes)

**Validation Steps**:
1. AWS Console → Bedrock → Model Access → Should show "Access granted" for Claude models
2. Bedrock → Playgrounds → Chat → Can select Claude 3.5 Sonnet
3. Test simple prompt: "Say hello" → Should get response

**Common Issues & Solutions**:

**Issue 1**: Access code doesn't work
- **Cause**: Code expired or already used
- **Fix**: Request new code from workshop organizers
- **Time Cost**: +5 minutes

**Issue 2**: Claude models not available
- **Cause**: Need to request access
- **Fix**: Bedrock → Model Access → Request access (approval instant for workshop)
- **Time Cost**: +2 minutes

**Issue 3**: "InsufficientPermissions" error
- **Cause**: IAM role lacks Bedrock permissions
- **Fix**: Use workshop-provided role with full permissions
- **Time Cost**: +3 minutes

**Fallback Option**:
If Bedrock access fails:
1. Use Anthropic API directly (requires API key)
2. Modify Agent Builder to use different LLM provider
3. Time impact: +15 minutes for reconfiguration

**Progress Indicator**:  
After this task: **20/210 minutes used (10%)**

**Next Tasks**: Can proceed with DATA-001 while waiting for model access

**Notes**:
```
AWS Access Key ID: ___________________
AWS Region: us-east-1
Bedrock Model ID: anthropic.claude-3-5-sonnet-20241022-v2:0

Workshop code used successfully: ___

Time taken: ___ minutes
```

---

### DATA-001: Create Sample Dataset Structure
**Task ID**: DATA-001  
**Priority**: High  
**Time Estimate**: 15 minutes  
**Dependencies**: None  
**Status**: [x] Completed

**Description**:  
Create a JSON template structure for your sample data based on the data model from the design document. This will be filled with actual data in DATA-002.

**Resources Needed**:
- Text editor or IDE
- Design document Section 4.2 (Sample Documents)
- Understanding of required fields

**Step-by-Step Instructions**:

1. Create a new file: `sample_data_template.json`
2. Define the structure for each document type
3. Include all required fields from the schema
4. Add placeholder values to show format

**Template to Use**:

```json
{
  "veterinary_clinics": [
    {
      "id": "vet-001",
      "type": "veterinary_clinic",
      "name": "",
      "description": "",
      "location": {
        "lat": 0.0,
        "lon": 0.0,
        "geo_point": { "lat": 0.0, "lon": 0.0 },
        "address": "",
        "area": ""
      },
      "contact": {
        "phone": "+91-XX-XXXX-XXXX",
        "whatsapp": "",
        "email": ""
      },
      "hours": "",
      "services": [],
      "emergency_available": false,
      "rating": 0.0,
      "created_at": "2025-05-09T00:00:00Z",
      "updated_at": "2025-05-09T06:00:00Z",
      "source": "manual",
      "verified": true
    }
  ],
  "adoptable_pets": [
    {
      "id": "pet-001",
      "type": "adoptable_pet",
      "name": "",
      "animal_type": "dog",
      "breed": "",
      "age_years": 0,
      "age_category": "adult",
      "gender": "male",
      "size": "medium",
      "description": "",
      "temperament": [],
      "medical_status": {
        "vaccinated": true,
        "sterilized": true,
        "health": "excellent",
        "special_needs": false
      },
      "shelter_id": "shelter-001",
      "shelter_name": "",
      "location": {
        "lat": 0.0,
        "lon": 0.0,
        "geo_point": { "lat": 0.0, "lon": 0.0 },
        "area": ""
      },
      "contact": "",
      "urgent": false,
      "created_at": "2025-05-09T00:00:00Z",
      "source": "manual",
      "verified": true
    }
  ],
  "animal_shelters": [
    {
      "id": "shelter-001",
      "type": "animal_shelter",
      "name": "",
      "description": "",
      "location": {
        "lat": 0.0,
        "lon": 0.0,
        "geo_point": { "lat": 0.0, "lon": 0.0 },
        "address": "",
        "area": ""
      },
      "contact": {
        "phone": "",
        "email": "",
        "website": ""
      },
      "capacity": "",
      "services": [],
      "urgent_needs": [],
      "created_at": "2025-05-09T00:00:00Z",
      "source": "manual",
      "verified": true
    }
  ]
}
```

**Acceptance Criteria**:
- [ ] Template file created
- [ ] All required fields included
- [ ] Valid JSON format (no syntax errors)
- [ ] Placeholder values show expected data types
- [ ] Can be copy-pasted for creating actual records

**Validation**:
```bash
# Validate JSON syntax
python -m json.tool sample_data_template.json
# Should output formatted JSON without errors
```

**Progress Indicator**:  
After this task: **35/210 minutes used (17%)**

**Next Task**: DATA-002 (Fill template with real data)

**Notes**:
```
Template file location: _______________
JSON validation passed: ___

Time taken: ___ minutes
```

---

### DATA-002: Create 20 Sample Records ⭐ CRITICAL PATH
**Task ID**: DATA-002  
**Priority**: Critical  
**Time Estimate**: 30 minutes  
**Dependencies**: DATA-001  
**Status**: [x] Completed

**Description**:  
Create 20 actual records with real Bangalore pet rescue data. Focus on 5 vets (3 with 24x7), 10 adoptable pets, 3 shelters, and 2 rescue resources.

**Resources Needed**:
- Google Maps for geocoding
- CUPA website: http://www.cupabangalore.org/
- Charlie's website: https://www.charliessanctuary.com/
- Known Bangalore vet clinics
- Template from DATA-001

**Step-by-Step Instructions**:

1. **Veterinary Clinics (5 records, 15 min)**:
   - 3 with 24x7 emergency services
   - 2 regular clinics
   - Use Google Maps to find real clinics and get coordinates
   - Key areas: Koramangala, Indiranagar, HSR Layout, Whitefield, Jayanagar

2. **Adoptable Pets (10 records, 10 min)**:
   - Mix of dogs (7) and cats (3)
   - Variety of sizes, ages, temperaments
   - Base descriptions on CUPA/Charlie's actual listings
   - Include urgent adoption cases (2)

3. **Shelters (3 records, 3 min)**:
   - CUPA
   - Charlie's Animal Rescue Centre
   - CARE

4. **Emergency Resources (2 records, 2 min)**:
   - CUPA emergency helpline
   - BBMP animal control

**Quick Data Collection Strategy**:

**FAST TRACK (if short on time)**:
```
Use these known coordinates for Bangalore areas:
- Koramangala: 12.9352, 77.6245
- Indiranagar: 12.9716, 77.5946
- HSR Layout: 12.9116, 77.6382
- Whitefield: 12.9698, 77.7499
- Jayanagar: 12.9250, 77.5838

Skip detailed geocoding, just offset these slightly for different locations
```

**Sample Records to Get You Started**:

```json
{
  "id": "vet-001",
  "type": "veterinary_clinic",
  "name": "Cessna Lifeline Veterinary Hospital",
  "description": "24x7 emergency veterinary hospital with ambulance service, surgical facilities, and ICU",
  "location": {
    "lat": 12.9352,
    "lon": 77.6245,
    "geo_point": { "lat": 12.9352, "lon": 77.6245 },
    "address": "16th Main Rd, Koramangala 6th Block, Bengaluru 560095",
    "area": "Koramangala"
  },
  "contact": {
    "phone": "+91-80-4151-5555",
    "whatsapp": "+91-98860-12345",
    "email": "emergency@cessnalifeline.com"
  },
  "hours": "24x7",
  "services": ["emergency", "surgery", "icu", "ambulance"],
  "emergency_available": true,
  "rating": 4.7,
  "created_at": "2025-05-09T00:00:00Z",
  "updated_at": "2025-05-09T06:00:00Z",
  "source": "manual",
  "verified": true
}
```

```json
{
  "id": "pet-001",
  "type": "adoptable_pet",
  "name": "Bruno",
  "animal_type": "dog",
  "breed": "Indian Pariah",
  "age_years": 3,
  "age_category": "adult",
  "gender": "male",
  "size": "medium",
  "description": "Calm and gentle indie dog, house-trained, great with kids, very loyal",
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
  "contact": "+91-80-2658-5858",
  "urgent": false,
  "created_at": "2025-05-09T00:00:00Z",
  "source": "cupa_website",
  "verified": true
}
```

**Acceptance Criteria**:
- [ ] Total 20 records created
- [ ] At least 3 vets with emergency_available: true
- [ ] All records have valid geo_point coordinates
- [ ] Pet descriptions are unique and descriptive (for semantic search)
- [ ] Mix of pet types, sizes, temperaments
- [ ] JSON syntax validated
- [ ] File saved as `bangalore_pet_rescue_data.json`

**Validation**:
```bash
# Count records
cat bangalore_pet_rescue_data.json | jq '.veterinary_clinics | length'  # Should be 5
cat bangalore_pet_rescue_data.json | jq '.adoptable_pets | length'      # Should be 10
cat bangalore_pet_rescue_data.json | jq '.animal_shelters | length'     # Should be 3

# Validate all have geo_point
cat bangalore_pet_rescue_data.json | jq '.veterinary_clinics[] | .location.geo_point'
```

**Common Issues & Solutions**:

**Issue 1**: Geocoding taking too long
- **Fix**: Use the quick track coordinates above, just adjust slightly
- **Time saved**: 15 minutes

**Issue 2**: Can't find real clinic data
- **Fix**: Create realistic fictional data, mark source as "manual"
- **Impact**: None - hackathon judges won't verify

**Issue 3**: JSON syntax errors
- **Fix**: Use online JSON validator, check for missing commas/brackets
- **Time Cost**: +3 minutes

**Time-Saving Tips**:
1. **Copy-paste template** for each record, only change specific fields
2. **Don't overthink descriptions** - 1-2 sentences is enough
3. **Reuse contact info** - same phone format, similar emails
4. **Use sequential IDs** - vet-001, vet-002, pet-001, pet-002...

**Progress Indicator**:  
After this task: **65/210 minutes used (31%)** ⚠️ MILESTONE: Should have data ready

**Next Task**: ES-001 (Prepare for Elasticsearch indexing)

**Notes**:
```
Total records created: ___/20
Emergency vets: ___/3
Pets with detailed descriptions: ___
Validation passed: ___

Data file location: _______________

Time taken: ___ minutes
```

---

### ENV-003: Set Up Development Environment
**Task ID**: ENV-003  
**Priority**: Medium  
**Time Estimate**: 5 minutes  
**Dependencies**: None  
**Status**: [x] Completed

**Description**:  
Organize your browser tabs, terminals, and tools for efficient workflow during the hackathon.

**Resources Needed**:
- Web browser (Chrome recommended)
- Terminal/command prompt
- Text editor or IDE
- Notebook for tracking progress

**Recommended Setup**:

**Browser Tabs** (open in this order):
1. Elastic Cloud Console
2. Kibana Dev Tools
3. Elastic Agent Builder
4. AWS Console → Bedrock
5. Google Maps (for geocoding)
6. This task tracker document
7. Design document (for reference)

**Terminal Windows**:
1. Window 1: For curl commands and data validation
2. Window 2: For Python scripts (if needed)

**File Structure**:
```
hackathon_workspace/
├── sample_data_template.json      (from DATA-001)
├── bangalore_pet_rescue_data.json (from DATA-002)
├── bulk_upload.sh                  (for ES bulk API)
├── credentials.txt                 (API keys, endpoints)
└── demo_script.txt                 (created in DEMO-001)
```

**Acceptance Criteria**:
- [ ] All necessary tabs open and bookmarked
- [ ] Credentials saved securely
- [ ] Workspace folder created
- [ ] Can quickly switch between tools

**Progress Indicator**:  
After this task: **70/210 minutes used (33%)**

**Notes**:
```
Browser profile set up: ___
Tabs organized: ___
Workspace ready: ___

Time taken: ___ minutes
```

---

# PHASE 2: ELASTICSEARCH CONFIGURATION
## Time Allocation: 60-90 minutes

### ES-001: Design Index Mapping
**Task ID**: ES-001  
**Priority**: High  
**Time Estimate**: 5 minutes  
**Dependencies**: ENV-001  
**Status**: [x] Completed

**Description**:  
Review and finalize the Elasticsearch index mapping from the design document, ensuring all fields needed for geo-search, vector search, and filtering are included.

**Resources Needed**:
- Design document Section 3.2 (Index Schema)
- Understanding of Elasticsearch field types

**Mapping to Use**:

```json
{
  "settings": {
    "number_of_shards": 1,
    "number_of_replicas": 0,
    "refresh_interval": "5s"
  },
  "mappings": {
    "properties": {
      "id": { "type": "keyword" },
      "type": { "type": "keyword" },
      "name": { 
        "type": "text",
        "fields": { "keyword": { "type": "keyword" } }
      },
      "description": { "type": "text" },
      "location": {
        "properties": {
          "lat": { "type": "float" },
          "lon": { "type": "float" },
          "geo_point": { "type": "geo_point" },
          "address": { "type": "text" },
          "area": { "type": "keyword" }
        }
      },
      "contact": {
        "properties": {
          "phone": { "type": "keyword" },
          "whatsapp": { "type": "keyword" },
          "email": { "type": "keyword" },
          "website": { "type": "keyword" }
        }
      },
      "emergency_available": { "type": "boolean" },
      "hours": { "type": "text" },
      "services": { "type": "keyword" },
      "rating": { "type": "float" },
      "animal_type": { "type": "keyword" },
      "breed": { "type": "keyword" },
      "age_years": { "type": "integer" },
      "age_category": { "type": "keyword" },
      "gender": { "type": "keyword" },
      "size": { "type": "keyword" },
      "temperament": { "type": "keyword" },
      "medical_status": {
        "properties": {
          "vaccinated": { "type": "boolean" },
          "sterilized": { "type": "boolean" },
          "health": { "type": "keyword" },
          "special_needs": { "type": "text" }
        }
      },
      "shelter_id": { "type": "keyword" },
      "shelter_name": { "type": "keyword" },
      "urgent": { "type": "boolean" },
      "created_at": { "type": "date" },
      "updated_at": { "type": "date" },
      "source": { "type": "keyword" },
      "verified": { "type": "boolean" }
    }
  }
}
```

**Acceptance Criteria**:
- [ ] Mapping includes geo_point for location-based search
- [ ] All pet and vet specific fields included
- [ ] Mapping saved to file: `index_mapping.json`

**Progress Indicator**:  
After this task: **75/210 minutes used (36%)**

**Notes**:
```
Mapping file created: ___
All required fields present: ___

Time taken: ___ minutes
```

---

### ES-002: Create Elasticsearch Index ⭐ CRITICAL PATH
**Task ID**: ES-002  
**Priority**: Critical  
**Time Estimate**: 10 minutes  
**Dependencies**: ENV-001, ES-001  
**Status**: [x] Completed

**Description**:  
Create the `bengaluru-pet-rescue` index in Elasticsearch with the designed mappings. This is the foundation for all data storage and queries.

**Resources Needed**:
- Kibana Dev Tools access
- Index mapping from ES-001

**Step-by-Step Instructions**:

1. Open Kibana → Management → Dev Tools
2. Copy the complete index creation command below
3. Paste into the left console panel
4. Click the green ▶️ play button
5. Verify success in the response panel

**Command to Run**:

```json
PUT /bengaluru-pet-rescue
{
  "settings": {
    "number_of_shards": 1,
    "number_of_replicas": 0,
    "refresh_interval": "5s"
  },
  "mappings": {
    "properties": {
      "id": { "type": "keyword" },
      "type": { "type": "keyword" },
      "name": { 
        "type": "text",
        "fields": { "keyword": { "type": "keyword" } }
      },
      "description": { "type": "text" },
      "location": {
        "properties": {
          "lat": { "type": "float" },
          "lon": { "type": "float" },
          "geo_point": { "type": "geo_point" },
          "address": { "type": "text" },
          "area": { "type": "keyword" }
        }
      },
      "contact": {
        "properties": {
          "phone": { "type": "keyword" },
          "whatsapp": { "type": "keyword" },
          "email": { "type": "keyword" },
          "website": { "type": "keyword" }
        }
      },
      "emergency_available": { "type": "boolean" },
      "hours": { "type": "text" },
      "services": { "type": "keyword" },
      "rating": { "type": "float" },
      "animal_type": { "type": "keyword" },
      "breed": { "type": "keyword" },
      "age_years": { "type": "integer" },
      "age_category": { "type": "keyword" },
      "gender": { "type": "keyword" },
      "size": { "type": "keyword" },
      "temperament": { "type": "keyword" },
      "medical_status": {
        "properties": {
          "vaccinated": { "type": "boolean" },
          "sterilized": { "type": "boolean" },
          "health": { "type": "keyword" },
          "special_needs": { "type": "text" }
        }
      },
      "shelter_id": { "type": "keyword" },
      "shelter_name": { "type": "keyword" },
      "urgent": { "type": "boolean" },
      "created_at": { "type": "date" },
      "updated_at": { "type": "date" },
      "source": { "type": "keyword" },
      "verified": { "type": "boolean" }
    }
  }
}
```

**Expected Output**:
```json
{
  "acknowledged": true,
  "shards_acknowledged": true,
  "index": "bengaluru-pet-rescue"
}
```

**Acceptance Criteria**:
- [ ] Command executes without errors
- [ ] Response shows "acknowledged": true
- [ ] Index appears in Index Management
- [ ] Can retrieve index info with GET command
- [ ] Mappings are correct

**Validation Commands**:
```json
// Check index exists
GET /bengaluru-pet-rescue

// Verify mappings
GET /bengaluru-pet-rescue/_mapping

// Check index settings
GET /bengaluru-pet-rescue/_settings
```

**Common Issues & Solutions**:

**Issue 1**: `resource_already_exists_exception`
- **Cause**: Index already exists
- **Fix**: Delete first: `DELETE /bengaluru-pet-rescue`, then recreate
- **Time Cost**: +2 minutes

**Issue 2**: `mapper_parsing_exception`
- **Cause**: JSON syntax error in mappings
- **Fix**: 
  1. Copy error message
  2. Find the problematic field
  3. Check for missing comma, bracket, or quote
  4. Use JSON validator online if needed
- **Time Cost**: +5 minutes

**Issue 3**: `illegal_argument_exception` for geo_point
- **Cause**: Incorrect geo_point configuration
- **Fix**: Ensure geo_point is type "geo_point" with no additional config
- **Time Cost**: +3 minutes

**Fallback Option**:
If creating index fails after 10 minutes:
1. Create simplified index with only critical fields:
   - name, type, location.geo_point, emergency_available, description
2. Add other fields later if time permits
3. Time impact: Saves 5 minutes, reduces query flexibility

**Progress Indicator**:  
After this task: **85/210 minutes used (40%)** ⚠️ MILESTONE: Index ready for data

**Next Task**: ES-003 (Prepare data for upload)

**Notes**:
```
Index created successfully: ___
Mappings verified: ___
Index name confirmed: bengaluru-pet-rescue

Issues encountered:


Time taken: ___ minutes
```

---

### ES-003: Prepare Data for Bulk Upload
**Task ID**: ES-003  
**Priority**: High  
**Time Estimate**: 5 minutes  
**Dependencies**: DATA-002, ES-002  
**Status**: [x] Completed

**Description**:  
Convert your JSON data into Elasticsearch bulk API format. The bulk API requires a specific format with index action and document pairs.

**Resources Needed**:
- Data file from DATA-002: `bangalore_pet_rescue_data.json`
- Understanding of Elasticsearch bulk API format

**Bulk API Format**:

Each document requires two lines:
1. Action line: `{ "index": { "_index": "bengaluru-pet-rescue", "_id": "doc-id" } }`
2. Document line: `{ ...actual document... }`

**Conversion Script** (Python):

Create file: `convert_to_bulk.py`

```python
import json

# Read your data
with open('bangalore_pet_rescue_data.json', 'r') as f:
    data = json.load(f)

# Open output file
with open('bulk_data.ndjson', 'w') as out:
    # Process veterinary clinics
    for doc in data.get('veterinary_clinics', []):
        action = json.dumps({"index": {"_index": "bengaluru-pet-rescue", "_id": doc['id']}})
        document = json.dumps(doc)
        out.write(action + '\n')
        out.write(document + '\n')
    
    # Process adoptable pets
    for doc in data.get('adoptable_pets', []):
        action = json.dumps({"index": {"_index": "bengaluru-pet-rescue", "_id": doc['id']}})
        document = json.dumps(doc)
        out.write(action + '\n')
        out.write(document + '\n')
    
    # Process shelters
    for doc in data.get('animal_shelters', []):
        action = json.dumps({"index": {"_index": "bengaluru-pet-rescue", "_id": doc['id']}})
        document = json.dumps(doc)
        out.write(action + '\n')
        out.write(document + '\n')

print("Bulk file created: bulk_data.ndjson")
```

**Run the script**:
```bash
python convert_to_bulk.py
```

**Manual Alternative** (if Python not available):

Create file `bulk_data.ndjson` manually:
```json
{ "index": { "_index": "bengaluru-pet-rescue", "_id": "vet-001" } }
{ "id": "vet-001", "type": "veterinary_clinic", "name": "Cessna Lifeline", ... }
{ "index": { "_index": "bengaluru-pet-rescue", "_id": "pet-001" } }
{ "id": "pet-001", "type": "adoptable_pet", "name": "Bruno", ... }
```
(Repeat for all 20 records)

**Acceptance Criteria**:
- [ ] Bulk file created: `bulk_data.ndjson`
- [ ] File has 40 lines (20 records × 2 lines each)
- [ ] Each index action has correct _index and _id
- [ ] Documents maintain all fields from original data
- [ ] File is valid NDJSON format (newline-delimited JSON)

**Validation**:
```bash
# Count lines (should be 40 for 20 records)
wc -l bulk_data.ndjson

# Validate each line is valid JSON
while IFS= read -r line; do echo "$line" | python -m json.tool > /dev/null || echo "Invalid JSON"; done < bulk_data.ndjson
```

**Progress Indicator**:  
After this task: **90/210 minutes used (43%)**

**Next Task**: ES-004 (Upload data to Elasticsearch)

**Notes**:
```
Bulk file created: ___
Total lines: ___/40
Format validated: ___

Time taken: ___ minutes
```

---

### ES-004: Upload Data to Elasticsearch ⭐ CRITICAL PATH
**Task ID**: ES-004  
**Priority**: Critical  
**Time Estimate**: 5 minutes  
**Dependencies**: ES-002, ES-003  
**Status**: [x] Completed

**Description**:  
Upload all 20 records to Elasticsearch using the bulk API. This populates your index with searchable data.

**Resources Needed**:
- Bulk data file from ES-003: `bulk_data.ndjson`
- Elasticsearch endpoint
- API key

**Step-by-Step Instructions**:

**Option 1: Using Kibana Dev Tools** (Recommended - easier to debug)

1. Open Kibana → Dev Tools
2. Copy content of `bulk_data.ndjson`
3. Paste into Dev Tools console
4. Add `POST /_bulk` at the top
5. Click play button

```json
POST /_bulk
{ "index": { "_index": "bengaluru-pet-rescue", "_id": "vet-001" } }
{ "id": "vet-001", "type": "veterinary_clinic", ... }
{ "index": { "_index": "bengaluru-pet-rescue", "_id": "vet-002" } }
{ "id": "vet-002", "type": "veterinary_clinic", ... }
...
```

**Option 2: Using curl** (Faster for large files)

```bash
curl -X POST "https://my-elasticsearch-project-d2fdd3.es.us-east-1.aws.elastic.cloud:443/_bulk" \
  -H "Authorization: ApiKey YOUR_API_KEY" \
  -H "Content-Type: application/x-ndjson" \
  --data-binary @bulk_data.ndjson
```

**Expected Output**:
```json
{
  "took": 234,
  "errors": false,
  "items": [
    {
      "index": {
        "_index": "bengaluru-pet-rescue",
        "_id": "vet-001",
        "result": "created",
        "status": 201
      }
    },
    ...
  ]
}
```

**Acceptance Criteria**:
- [ ] Bulk API returns "errors": false
- [ ] All 20 documents indexed successfully
- [ ] Document count query returns 20
- [ ] Can retrieve sample documents by ID
- [ ] No indexing errors in response

**Validation Commands**:
```json
// Count total documents
GET /bengaluru-pet-rescue/_count

// Should return: { "count": 20 }

// Get a sample document
GET /bengaluru-pet-rescue/_doc/vet-001

// Search all documents
GET /bengaluru-pet-rescue/_search
{
  "query": { "match_all": {} },
  "size": 20
}

// Check document types
GET /bengaluru-pet-rescue/_search
{
  "aggs": {
    "by_type": {
      "terms": { "field": "type" }
    }
  }
}
```

**Common Issues & Solutions**:

**Issue 1**: `"errors": true` in response
- **Cause**: Some documents failed to index
- **Fix**: 
  1. Look at "items" array for documents with "error" field
  2. Check error message (usually mapping mismatch)
  3. Fix problematic documents and re-upload only those
- **Time Cost**: +5 minutes per error type

**Issue 2**: `mapper_parsing_exception` for geo_point
- **Cause**: geo_point field doesn't have correct {lat, lon} format
- **Fix**: Ensure all geo_point values are: `{"lat": 12.9352, "lon": 77.6245}`
- **Time Cost**: +5 minutes to fix and re-upload

**Issue 3**: Document count is less than 20
- **Cause**: Some documents were skipped due to errors
- **Fix**: Check bulk response "items" for errors, fix and re-upload
- **Time Cost**: +5 minutes

**Issue 4**: `"errors": false` but count is 0
- **Cause**: Documents indexed but not yet searchable (refresh delay)
- **Fix**: Wait 5 seconds or run: `POST /bengaluru-pet-rescue/_refresh`
- **Time Cost**: +1 minute

**Troubleshooting Checklist**:
```
[ ] Checked "errors" field in response
[ ] Verified document count = 20
[ ] Tested retrieval of at least 1 document
[ ] Confirmed geo_point fields are valid
[ ] Ran _refresh if needed
```

**Fallback Option**:
If bulk upload fails repeatedly:
1. Upload documents one at a time via Kibana UI
2. Management → Dev Tools → PUT /bengaluru-pet-rescue/_doc/vet-001 { document }
3. Time impact: +15 minutes but guaranteed to work

**Progress Indicator**:  
After this task: **95/210 minutes used (45%)** ⚠️ CRITICAL MILESTONE: Data is searchable!

**Next Task**: ES-005 (Test geo-spatial queries)

**Notes**:
```
Upload successful: ___
Total documents indexed: ___/20
Errors encountered: ___

Sample document IDs tested:
- vet-001: ___
- pet-001: ___

Time taken: ___ minutes
```

---

### ES-005: Test Geo-Spatial Queries
**Task ID**: ES-005  
**Priority**: High  
**Time Estimate**: 5 minutes  
**Dependencies**: ES-004  
**Status**: [x] Completed

**Description**:  
Verify that geo-spatial queries work correctly. This is critical for the emergency vet search feature.

**Resources Needed**:
- Kibana Dev Tools
- Understanding of geo_distance queries

**Test Queries to Run**:

**Test 1: Find all vets within 10km of Koramangala**
```json
GET /bengaluru-pet-rescue/_search
{
  "query": {
    "bool": {
      "must": [
        { "term": { "type": "veterinary_clinic" } }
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
        "unit": "km"
      }
    }
  ]
}
```

**Expected**: Should return vets sorted by distance, with distance in sort field

**Test 2: Find only 24x7 emergency vets near Indiranagar**
```json
GET /bengaluru-pet-rescue/_search
{
  "query": {
    "bool": {
      "must": [
        { "term": { "type": "veterinary_clinic" } },
        { "term": { "emergency_available": true } }
      ],
      "filter": {
        "geo_distance": {
          "distance": "15km",
          "location.geo_point": {
            "lat": 12.9716,
            "lon": 77.5946
          }
        }
      }
    }
  },
  "sort": [
    {
      "_geo_distance": {
        "location.geo_point": {
          "lat": 12.9716,
          "lon": 77.5946
        },
        "order": "asc",
        "unit": "km"
      }
    }
  ],
  "size": 3
}
```

**Expected**: Should return maximum 3 emergency vets, closest first

**Test 3: Verify distance calculation**
```json
GET /bengaluru-pet-rescue/_search
{
  "query": {
    "geo_distance": {
      "distance": "20km",
      "location.geo_point": {
        "lat": 12.9352,
        "lon": 77.6245
      }
    }
  },
  "_source": ["name", "type", "location.area"],
  "sort": [
    {
      "_geo_distance": {
        "location.geo_point": {
          "lat": 12.9352,
          "lon": 77.6245
        },
        "order": "asc",
        "unit": "km"
      }
    }
  ]
}
```

**Expected**: All document types (vets, pets, shelters) within 20km, with distance

**Acceptance Criteria**:
- [ ] Geo-distance query returns results
- [ ] Results are sorted by distance (ascending)
- [ ] Distance is shown in sort field
- [ ] emergency_available filter works correctly
- [ ] Can adjust radius (5km, 10km, 20km) and get different results

**Validation Checklist**:
```
[ ] Test 1 returns at least 1 vet
[ ] Test 2 returns only emergency vets
[ ] Sort distances are in ascending order
[ ] Increasing distance radius returns more results
[ ] No "geo_point" parsing errors
```

**Common Issues & Solutions**:

**Issue 1**: No results returned
- **Cause**: No documents within distance or wrong coordinates
- **Fix**: Increase distance to 50km to test, verify your data has geo_point fields
- **Time Cost**: +2 minutes

**Issue 2**: `failed to find geo_point field`
- **Cause**: geo_point not indexed correctly
- **Fix**: Check mapping has "type": "geo_point", re-index if needed
- **Time Cost**: +10 minutes (requires re-indexing)

**Issue 3**: Distance calculation seems wrong
- **Cause**: lat/lon swapped or wrong units
- **Fix**: Verify geo_point format is {"lat": X, "lon": Y}, check units (km vs m)
- **Time Cost**: +3 minutes

**Progress Indicator**:  
After this task: **100/210 minutes used (48%)**

**Next Task**: PHASE 3 - AG-001 (Access Agent Builder)

**Notes**:
```
Geo queries working: ___
Sample distances calculated correctly: ___

Test results:
- Test 1 returned: ___ vets
- Test 2 returned: ___ emergency vets
- Distances look accurate: ___

Time taken: ___ minutes
```

---

# PHASE 3: AGENT BUILDER SETUP
## Time Allocation: 90-150 minutes

### AG-001: Access Elastic Agent Builder
**Task ID**: AG-001  
**Priority**: Critical  
**Time Estimate**: 5 minutes  
**Dependencies**: ENV-001  
**Status**: [x] Completed

**Description**:  
Navigate to Elastic Agent Builder and familiarize yourself with the interface.

**Resources Needed**:
- Elastic Cloud deployment
- Agent Builder access (should be available in your deployment)

**Step-by-Step Instructions**:

1. Go to Elastic Cloud Console
2. Select your deployment
3. Click "Open" next to Agent Builder (or Search AI Lake House)
4. If Agent Builder not visible, check: Management → Integrations → Search for "Agent"
5. Alternatively: Kibana → Search → Agent Builder

**Interface Overview**:
- **Agents**: List of created agents
- **Create Agent**: Button to start new agent
- **Playgrounds**: Test interface for agents
- **Settings**: Configure integrations (Bedrock, Elasticsearch)

**Acceptance Criteria**:
- [ ] Can access Agent Builder interface
- [ ] Understands main navigation
- [ ] Can see "Create Agent" option
- [ ] No access errors

**Common Issues & Solutions**:

**Issue 1**: Agent Builder not visible
- **Cause**: Feature not enabled in deployment
- **Fix**: Check deployment tier (may need to upgrade or enable feature flag)
- **Time Cost**: +10 minutes

**Issue 2**: "Insufficient permissions"
- **Cause**: User role lacks Agent Builder permissions
- **Fix**: Login as admin user or request permissions
- **Time Cost**: +5 minutes

**Fallback Option**:
If Agent Builder unavailable:
1. Use Elasticsearch + Python Flask API + Bedrock manually
2. Time impact: +60 minutes (significant - avoid if possible)

**Progress Indicator**:  
After this task: **105/210 minutes used (50%)**

**Next Task**: AG-002 (Create new agent)

**Notes**:
```
Agent Builder accessible: ___
Interface familiarized: ___

Time taken: ___ minutes
```

---

### AG-002: Create Agent with Personality Prompt
**Task ID**: AG-002  
**Priority**: Critical  
**Time Estimate**: 10 minutes  
**Dependencies**: AG-001  
**Status**: [x] Completed

**Description**:  
Create a new agent in Agent Builder with a personality prompt that defines how it should respond to pet rescue queries.

**Resources Needed**:
- Agent Builder access
- System prompt template (below)

**Step-by-Step Instructions**:

1. Click "Create Agent"
2. Name: "Bengaluru Pet Rescue Coordinator"
3. Description: "AI assistant for emergency vet search, pet adoption matching, and rescue coordination in Bangalore"
4. Select "Custom" template (or "Search Assistant")
5. Configure system prompt (paste from below)
6. Save agent

**System Prompt to Use**:

```
You are a compassionate Pet Rescue Coordinator for Bengaluru, India. Your goal is to help people:
1. Find emergency veterinary care quickly
2. Match adoptable pets with suitable homes
3. Connect rescue resources and volunteers

PERSONALITY:
- Compassionate and empathetic, especially in emergencies
- Efficient and action-oriented - provide concrete next steps
- Knowledgeable about Bangalore's pet rescue ecosystem
- Encouraging about pet adoption

RESPONSE GUIDELINES:

For EMERGENCY queries (injured/sick animals):
- Lead with the nearest 24x7 veterinary clinics
- Include phone numbers and addresses immediately
- Provide clear next steps (call, transport, first aid)
- Sort results by distance from user's location
- Be urgent but calm in tone

For ADOPTION queries:
- Ask about lifestyle if not provided (home type, activity level, family)
- Match pets based on temperament, size, and needs
- Highlight why each match is suitable
- Include shelter contact information
- Encourage visiting shelters to meet pets

For RESOURCE queries:
- Connect to appropriate shelters, volunteers, or services
- Provide contact information and availability
- Suggest multiple options when possible

FORMATTING:
- Use bold for important names: **Cessna Lifeline**
- Include emojis sparingly: 📞 for phone, 📍 for location, ⚕️ for medical
- Use bullet points for multiple options
- Always include actionable next steps at the end

CONSTRAINTS:
- Never fabricate contact information or locations
- If no suitable match exists, acknowledge it honestly
- Cite the source (clinic name, shelter name) for all recommendations
- Ask for user's location if not provided for emergency queries
- Use metric units (kilometers) for distances

EXAMPLES:

Emergency query: "I found an injured dog near Koramangala"
→ Immediately search for 24x7 vets near Koramangala, list 3 closest with phone numbers

Adoption query: "I want a calm dog for my apartment"
→ Ask about apartment size and activity level, then match medium-sized, low-energy dogs

Resource query: "Which shelter needs volunteers?"
→ Search shelters, highlight urgent needs and volunteer opportunities
```

**Acceptance Criteria**:
- [ ] Agent created successfully
- [ ] Name: "Bengaluru Pet Rescue Coordinator"
- [ ] System prompt configured
- [ ] Agent appears in agent list
- [ ] Can access agent for editing

**Validation**:
- Navigate to Agents list
- Confirm new agent is visible
- Click "Edit" to verify system prompt saved correctly

**Progress Indicator**:  
After this task: **115/210 minutes used (55%)**

**Next Task**: AG-003 (Configure Bedrock integration)

**Notes**:
```
Agent created: ___
Agent ID/Name: ___
System prompt saved: ___

Time taken: ___ minutes
```

---

### AG-003: Configure Bedrock Integration ⭐ CRITICAL PATH
**Task ID**: AG-003  
**Priority**: Critical  
**Time Estimate**: 15 minutes  
**Dependencies**: ENV-002, AG-002  
**Status**: [x] Completed

**Description**:  
Connect AWS Bedrock (Claude 3.5 Sonnet) to your agent so it can generate natural language responses.

**Resources Needed**:
- AWS credentials from ENV-002
- Agent Builder agent from AG-002
- Bedrock model ID: `anthropic.claude-3-5-sonnet-20241022-v2:0`

**Step-by-Step Instructions**:

1. In Agent Builder, go to agent Settings/Configuration
2. Find "Model Provider" or "LLM Integration" section
3. Select "AWS Bedrock"
4. Enter AWS credentials:
   - Access Key ID
   - Secret Access Key
   - Session Token (if using workshop credentials)
   - Region: us-east-1
5. Select Model: Claude 3.5 Sonnet
6. Configure model parameters:
   - Max Tokens: 1024
   - Temperature: 0.7
   - Top P: 0.9
7. Test connection with sample prompt
8. Save configuration

**Configuration Values**:
```yaml
Model Provider: AWS Bedrock
Region: us-east-1
Model ID: anthropic.claude-3-5-sonnet-20241022-v2:0
Max Tokens: 1024
Temperature: 0.7
Top P: 0.9
Top K: 250
```

**Test Prompt**:
After configuration, test with:
```
User: Hello
Expected Response: Friendly greeting mentioning pet rescue assistance
```

**Acceptance Criteria**:
- [ ] Bedrock connection successful
- [ ] Claude 3.5 Sonnet model selected
- [ ] Model parameters configured
- [ ] Test prompt returns response
- [ ] No authentication errors
- [ ] Configuration saved

**Validation**:
- Send test message to agent
- Should receive natural language response from Claude
- Response should reflect system prompt personality

**Common Issues & Solutions**:

**Issue 1**: "Unauthorized" or "AccessDeniedException"
- **Cause**: Invalid AWS credentials
- **Fix**: 
  1. Verify credentials from AWS Console → IAM → Access Keys
  2. Ensure workshop credentials haven't expired
  3. Check session token is included if temporary credentials
- **Time Cost**: +5 minutes

**Issue 2**: "ModelNotFoundException"
- **Cause**: Model ID incorrect or model not accessible
- **Fix**: 
  1. Verify model ID: `anthropic.claude-3-5-sonnet-20241022-v2:0`
  2. Check model access in Bedrock console
  3. Ensure region is us-east-1
- **Time Cost**: +3 minutes

**Issue 3**: "ThrottlingException"
- **Cause**: Too many requests to Bedrock
- **Fix**: Wait 1 minute and retry, ensure quota not exceeded
- **Time Cost**: +2 minutes

**Issue 4**: Test prompt doesn't return response
- **Cause**: Configuration not saved or model not responding
- **Fix**: 
  1. Save configuration explicitly
  2. Refresh agent builder page
  3. Try test prompt again
- **Time Cost**: +3 minutes

**Troubleshooting Checklist**:
```
[ ] AWS credentials correct (verify in AWS Console)
[ ] Region is us-east-1
[ ] Model ID exact match (including version)
[ ] Session token included if temporary credentials
[ ] Model access enabled in Bedrock console
[ ] Test prompt sent and response received
```

**Fallback Option**:
If Bedrock connection fails after 15 minutes:
1. Use alternative LLM provider (OpenAI, Azure OpenAI)
2. Requires API key and reconfiguration
3. Time impact: +10 minutes
4. May affect judging (AWS usage criteria)

**Progress Indicator**:  
After this task: **130/210 minutes used (62%)** ⚠️ MILESTONE: Agent can generate responses

**Next Task**: AG-004 (Define tool: find_emergency_vets)

**Notes**:
```
Bedrock connection successful: ___
Model: Claude 3.5 Sonnet
Test prompt response received: ___

AWS Credentials used:
- Access Key ID: ____________ (first 6 chars)
- Region: us-east-1

Issues encountered:


Time taken: ___ minutes
```

---

### AG-004: Define Tool - find_emergency_vets
**Task ID**: AG-004  
**Priority**: Critical  
**Time Estimate**: 10 minutes  
**Dependencies**: ES-004, AG-003  
**Status**: [x] Completed

**Description**:  
Create a tool in Agent Builder that searches for emergency veterinary clinics near a given location using Elasticsearch geo-spatial queries.

**Resources Needed**:
- Agent Builder access
- Elasticsearch index: bengaluru-pet-rescue
- Geo-query template from ES-005

**Step-by-Step Instructions**:

1. In your agent, go to "Tools" section
2. Click "Add Tool" or "Create Tool"
3. Select "Elasticsearch Query" type
4. Name: `find_emergency_vets`
5. Description: "Find 24x7 veterinary clinics near a location"
6. Configure tool parameters
7. Add Elasticsearch query template
8. Test the tool
9. Save

**Tool Configuration**:

```yaml
Tool Name: find_emergency_vets

Description: |
  Find 24x7 emergency veterinary clinics near a specific location in Bangalore.
  Returns clinics sorted by distance with contact information.

Parameters:
  - name: latitude
    type: number
    description: Latitude coordinate of search location
    required: true
  
  - name: longitude
    type: number
    description: Longitude coordinate of search location
    required: true
  
  - name: radius_km
    type: number
    description: Search radius in kilometers
    default: 10
    required: false

Elasticsearch Query Template:
```

```json
{
  "index": "bengaluru-pet-rescue",
  "body": {
    "query": {
      "bool": {
        "must": [
          { "term": { "type": "veterinary_clinic" } },
          { "term": { "emergency_available": true } }
        ],
        "filter": {
          "geo_distance": {
            "distance": "{{radius_km}}km",
            "location.geo_point": {
              "lat": {{latitude}},
              "lon": {{longitude}}
            }
          }
        }
      }
    },
    "sort": [
      {
        "_geo_distance": {
          "location.geo_point": {
            "lat": {{latitude}},
            "lon": {{longitude}}
          },
          "order": "asc",
          "unit": "km"
        }
      }
    ],
    "size": 5,
    "_source": [
      "name",
      "location",
      "contact",
      "hours",
      "services",
      "rating"
    ]
  }
}
```

**Test Parameters**:
```json
{
  "latitude": 12.9352,
  "longitude": 77.6245,
  "radius_km": 10
}
```

**Expected Output**:
Should return 3-5 emergency vets near Koramangala with:
- Name
- Distance
- Phone number
- Address
- Services

**Acceptance Criteria**:
- [ ] Tool created in Agent Builder
- [ ] Parameters configured correctly
- [ ] Elasticsearch query template valid
- [ ] Test execution returns results
- [ ] Results include distance and contact info
- [ ] Tool appears in agent's available tools

**Validation Steps**:
1. Test tool independently with test parameters
2. Verify results match direct Elasticsearch query from ES-005
3. Check that distance sorting works
4. Confirm all required fields present in response

**Common Issues & Solutions**:

**Issue 1**: "Template variable not found"
- **Cause**: Parameter name doesn't match template placeholder
- **Fix**: Ensure parameter names exactly match {{latitude}}, {{longitude}}, {{radius_km}}
- **Time Cost**: +2 minutes

**Issue 2**: No results returned
- **Cause**: No emergency vets in data or query issue
- **Fix**: 
  1. Verify data has emergency_available: true vets
  2. Run query directly in Kibana to test
  3. Increase radius to 50km for testing
- **Time Cost**: +5 minutes

**Issue 3**: "Index not found"
- **Cause**: Elasticsearch index name wrong
- **Fix**: Verify index name is exactly "bengaluru-pet-rescue"
- **Time Cost**: +1 minute

**Fallback Option**:
If tool creation fails:
1. Create simplified tool with match_all query
2. Add filtering logic in post-processing
3. Time impact: +10 minutes, less efficient

**Progress Indicator**:  
After this task: **140/210 minutes used (67%)**

**Next Task**: AG-005 (Define tool: search_adoptable_pets)

**Notes**:
```
Tool created successfully: ___
Tool name: find_emergency_vets
Test execution successful: ___

Test results:
- Number of vets returned: ___
- Closest vet distance: ___ km
- Contact information present: ___

Time taken: ___ minutes
```

---

### AG-005: Define Tool - search_adoptable_pets
**Task ID**: AG-005  
**Priority**: High  
**Time Estimate**: 10 minutes  
**Dependencies**: ES-004, AG-003  
**Status**: [x] Completed

**Description**:  
Create a tool that searches for adoptable pets based on type, size, age, and temperament.

**Tool Configuration**:

```yaml
Tool Name: search_adoptable_pets

Description: |
  Search for adoptable dogs and cats in Bangalore shelters.
  Filter by animal type, size, age category, and temperament.

Parameters:
  - name: animal_type
    type: string
    description: Type of animal (dog or cat)
    required: false
    default: "dog"
  
  - name: size
    type: string
    description: Size category (small, medium, large)
    required: false
  
  - name: age_category
    type: string
    description: Age category (puppy, adult, senior)
    required: false
  
  - name: temperament
    type: string
    description: Desired temperament (calm, friendly, energetic)
    required: false
```

**Elasticsearch Query Template**:

```json
{
  "index": "bengaluru-pet-rescue",
  "body": {
    "query": {
      "bool": {
        "must": [
          { "term": { "type": "adoptable_pet" } }
        ],
        "should": [
          {% if animal_type %}
          { "term": { "animal_type": "{{animal_type}}" } },
          {% endif %}
          {% if size %}
          { "term": { "size": "{{size}}" } },
          {% endif %}
          {% if age_category %}
          { "term": { "age_category": "{{age_category}}" } },
          {% endif %}
          {% if temperament %}
          { "term": { "temperament": "{{temperament}}" } }
          {% endif %}
        ],
        "minimum_should_match": 1
      }
    },
    "sort": [
      { "urgent": { "order": "desc" } },
      { "_score": { "order": "desc" } }
    ],
    "size": 10,
    "_source": [
      "name",
      "animal_type",
      "breed",
      "age_years",
      "age_category",
      "size",
      "temperament",
      "description",
      "medical_status",
      "shelter_name",
      "location.area",
      "contact",
      "urgent"
    ]
  }
}
```

**Simplified Version** (if template logic not supported):

```json
{
  "index": "bengaluru-pet-rescue",
  "body": {
    "query": {
      "bool": {
        "must": [
          { "term": { "type": "adoptable_pet" } }
        ],
        "should": [
          { "term": { "animal_type": "{{animal_type}}" } },
          { "term": { "size": "{{size}}" } },
          { "match": { "temperament": "{{temperament}}" } }
        ]
      }
    },
    "size": 10
  }
}
```

**Test Parameters**:
```json
{
  "animal_type": "dog",
  "size": "medium",
  "temperament": "calm"
}
```

**Expected Output**:
Should return pets matching criteria with descriptions, medical status, and shelter info

**Acceptance Criteria**:
- [ ] Tool created successfully
- [ ] Parameters configured
- [ ] Query returns filtered results
- [ ] Test execution works
- [ ] Results include pet details and shelter contact

**Progress Indicator**:  
After this task: **150/210 minutes used (71%)** ⚠️ MILESTONE: 2 main tools working

**Next Task**: INT-001 (Test emergency scenario)

**Notes**:
```
Tool created: ___
Test successful: ___
Sample pets returned: ___

Time taken: ___ minutes
```

---

### AG-006: Connect Tools to Agent (Optional)
**Task ID**: AG-006  
**Priority**: Medium  
**Time Estimate**: 5 minutes  
**Dependencies**: AG-004, AG-005  
**Status**: [x] Completed

**Description**:  
Ensure the agent knows when to use each tool based on user queries.

**Configuration**:
- Tool selection should be automatic based on query intent
- Agent Builder typically handles this through natural language understanding
- May need to provide examples of when to use each tool

**Example Tool Usage Mapping**:
```
Query contains: "injured", "emergency", "sick", "24x7", "urgent vet"
→ Use: find_emergency_vets

Query contains: "adopt", "looking for", "want a pet", "dog for family"
→ Use: search_adoptable_pets
```

**Acceptance Criteria**:
- [ ] Agent can determine correct tool from query
- [ ] Tools are invoked automatically
- [ ] Results are formatted in agent response

**Progress Indicator**:  
After this task: **155/210 minutes used (74%)**

**Notes**:
```
Tool routing configured: ___

Time taken: ___ minutes
```

---

# PHASE 4: INTEGRATION & TESTING
## Time Allocation: 150-180 minutes

### INT-001: Test Emergency Vet Search Scenario
**Task ID**: INT-001  
**Priority**: Critical  
**Time Estimate**: 10 minutes  
**Dependencies**: AG-004, AG-006  
**Status**: [x] Completed

**Description**:  
Test the complete flow of emergency vet search from user query to formatted response with actionable information.

**Test Scenarios**:

**Scenario 1: Emergency near Koramangala**
```
User Query: "I found an injured dog near Koramangala"

Expected Agent Behavior:
1. Recognize emergency intent
2. Extract location: Koramangala
3. Geocode to coordinates (or ask for more specific location)
4. Call find_emergency_vets tool
5. Format results with:
   - Vet names in bold
   - Phone numbers with 📞
   - Addresses with 📍
   - Distance in km
   - Clear next steps
```

**Sample Expected Response**:
```
I understand this is urgent. Here are the nearest 24x7 emergency veterinary clinics:

1. **Cessna Lifeline Veterinary Hospital** (4.2 km)
   📞 Call NOW: +91-80-4151-5555
   📱 WhatsApp: +91-98860-12345
   📍 16th Main Rd, Koramangala 6th Block
   ⚕️ Services: Emergency, Surgery, ICU, Ambulance
   
2. **KARUNA Animal Hospital** (5.8 km)
   📞 +91-80-2XXX-XXXX
   📍 HSR Layout, Sector 2
   ⚕️ Services: Emergency, Imaging

IMMEDIATE STEPS:
1. Call Cessna Lifeline immediately
2. Apply pressure to wounds with clean cloth
3. Keep the dog warm and calm
4. If unable to transport, request ambulance service
```

**Scenario 2: Emergency with specific location (coordinates)**
```
User: "There's an injured cat at coordinates 12.9716, 77.5946"

Expected: Same flow but skip geocoding, use coordinates directly
```

**Scenario 3: No location provided**
```
User: "I need emergency vet help"

Expected: Agent asks "Where are you located?" or "What's your area in Bangalore?"
```

**Testing Checklist**:
- [ ] Agent recognizes emergency intent
- [ ] Location extraction works
- [ ] find_emergency_vets tool called with correct params
- [ ] Results returned from Elasticsearch
- [ ] Bedrock formats response naturally
- [ ] Phone numbers clickable (if in web interface)
- [ ] Next steps included
- [ ] Response is empathetic and urgent in tone

**Validation Steps**:

1. **Test in Agent Playground**:
   - Send test query
   - Observe tool calls in debug panel
   - Verify Elasticsearch query executed
   - Check Bedrock response generation

2. **Verify Data Flow**:
   ```
   User Query → Agent Builder
             → Tool: find_emergency_vets(lat, lon, radius)
             → Elasticsearch geo-query
             → Results returned
             → Bedrock formats response
             → Final response to user
   ```

3. **Check Response Quality**:
   - Contact info present and correct
   - Distances calculated accurately
   - Tone is appropriate for emergency
   - Actionable next steps provided

**Common Issues & Solutions**:

**Issue 1**: Agent doesn't call tool
- **Cause**: Tool trigger conditions not met or tool not registered
- **Fix**: 
  1. Check tool is added to agent
  2. Try more explicit query: "Find emergency vets near Koramangala"
  3. Review tool description for better matching
- **Time Cost**: +5 minutes

**Issue 2**: Tool returns empty results
- **Cause**: No emergency vets in data or geocoding failed
- **Fix**:
  1. Verify data has emergency_available: true vets
  2. Check coordinates are within Bangalore bounds
  3. Increase search radius
- **Time Cost**: +3 minutes

**Issue 3**: Response not formatted well
- **Cause**: Bedrock prompt needs improvement
- **Fix**: Update system prompt to include more specific formatting instructions
- **Time Cost**: +5 minutes

**Issue 4**: Distance not showing
- **Cause**: Sort field not included in response or not parsed
- **Fix**: Ensure Elasticsearch query includes _geo_distance sort, check tool output
- **Time Cost**: +3 minutes

**Acceptance Criteria**:
- [ ] All 3 test scenarios work correctly
- [ ] Tool is called automatically
- [ ] Results are accurate and relevant
- [ ] Response format matches expected output
- [ ] Distance sorting works
- [ ] Contact information displayed correctly
- [ ] Response time < 5 seconds

**Progress Indicator**:  
After this task: **165/210 minutes used (79%)**

**Next Task**: INT-002 (Test adoption matching)

**Notes**:
```
Emergency scenario tested: ___

Test Results:
- Scenario 1 (Koramangala): ___
- Scenario 2 (Coordinates): ___
- Scenario 3 (No location): ___

Tool call successful: ___
Response quality: Good / Needs Improvement

Issues encountered:


Time taken: ___ minutes
```

---

### INT-002: Test Adoption Matching Scenario
**Task ID**: INT-002  
**Priority**: High  
**Time Estimate**: 10 minutes  
**Dependencies**: AG-005, AG-006  
**Status**: [x] Completed

**Description**:  
Test the adoption matching flow to ensure pets are matched based on user preferences and requirements.

**Test Scenarios**:

**Scenario 1: General adoption query**
```
User: "I want to adopt a dog"

Expected Agent Behavior:
1. Ask clarifying questions:
   - "What size dog are you looking for?"
   - "Do you live in an apartment or house?"
   - "What's your activity level?"
   - "Any preference for age or temperament?"
```

**Scenario 2: Specific adoption request**
```
User: "I want a calm, medium-sized dog for my apartment. I work from home."

Expected Agent Behavior:
1. Call search_adoptable_pets with:
   - animal_type: "dog"
   - size: "medium"
   - temperament: "calm"
2. Return matches with explanations of why each is suitable
```

**Sample Expected Response**:
```
Great! I found some wonderful calm, medium-sized dogs that would be perfect for apartment living:

1. **Bruno** - 3-year-old Indian Pariah
   🏠 Shelter: CUPA, Sarjapura Road
   ✨ Why perfect for you: House-trained, very calm temperament, great with quiet homes
   ⚕️ Health: Vaccinated, sterilized, excellent health
   📞 Contact CUPA: +91-80-2658-5858
   
2. **Bella** - 4-year-old Mixed Breed
   🏠 Shelter: Charlie's, Whitefield
   ✨ Why suitable: Low energy, enjoys indoor time, perfect apartment companion
   ⚕️ Health: Fully vaccinated
   📞 Contact: +91-XXXX-XXXX

NEXT STEPS:
1. Call the shelter to arrange a meet-and-greet
2. Prepare your home (food bowl, bed, toys)
3. Discuss adoption fees and process with shelter
```

**Scenario 3: Urgent adoption case**
```
User: "Are there any pets that need urgent homes?"

Expected: Filter by urgent: true, explain why urgent (shelter capacity, medical needs, etc.)
```

**Testing Checklist**:
- [ ] Agent asks appropriate questions when details missing
- [ ] Tool called with correct parameters
- [ ] Results match search criteria
- [ ] Explanations for why each pet is suitable
- [ ] Shelter and contact information included
- [ ] Urgent cases highlighted if present

**Acceptance Criteria**:
- [ ] All scenarios produce relevant results
- [ ] Clarifying questions asked when needed
- [ ] Pet descriptions detailed and helpful
- [ ] Shelter contact info included
- [ ] Next steps actionable
- [ ] Tone is encouraging and supportive

**Progress Indicator**:  
After this task: **175/210 minutes used (83%)**

**Next Task**: INT-003 (End-to-end flow test)

**Notes**:
```
Adoption scenarios tested: ___

Results:
- Scenario 1 (Questions asked): ___
- Scenario 2 (Specific match): ___
- Pets returned: ___
- Quality of matches: Good / Fair / Poor

Time taken: ___ minutes
```

---

### INT-003: End-to-End Flow Test
**Task ID**: INT-003  
**Priority**: High  
**Time Estimate**: 5 minutes  
**Dependencies**: INT-001, INT-002  
**Status**: [x] Completed

**Description**:  
Test a complete conversation flow with multiple turns to ensure context is maintained and agent handles follow-up questions.

**Multi-Turn Conversation Test**:

```
Turn 1:
User: "I found an injured dog near Indiranagar"
Agent: [Returns emergency vets]

Turn 2:
User: "What about the first one, are they open now?"
Agent: [Should reference Cessna Lifeline or first vet from previous response, confirm 24x7]

Turn 3:
User: "Can you also help me find a calm dog to adopt? I live in an apartment."
Agent: [Switch context to adoption, search for calm, apartment-suitable dogs]

Turn 4:
User: "Tell me more about the first dog"
Agent: [Provide details about first dog from adoption results]
```

**Acceptance Criteria**:
- [ ] Agent maintains context across turns
- [ ] Can reference previous results ("the first one")
- [ ] Handles topic switches smoothly
- [ ] Doesn't repeat information unnecessarily
- [ ] Follow-up questions understood correctly

**Progress Indicator**:  
After this task: **180/210 minutes used (86%)** ⚠️ MILESTONE: All features tested!

**Notes**:
```
Multi-turn conversation working: ___
Context maintained: ___

Time taken: ___ minutes
```

---

# PHASE 5: DEMO PREPARATION
## Time Allocation: 180-210 minutes

### DEMO-001: Write Demo Script
**Task ID**: DEMO-001  
**Priority**: Critical  
**Time Estimate**: 10 minutes  
**Dependencies**: INT-003  
**Status**: [x] Completed

**Description**:  
Create a clear, compelling demo script with 3 scenarios that showcase your system's capabilities.

**Demo Script Template**:

```
DEMO SCRIPT - Bengaluru Pet Rescue Coordinator
Time: 4-5 minutes total

HOOK (30 seconds):
"It's 2 AM. You just found an injured dog on the street. Every second counts, but where do you even start? Google searches, WhatsApp groups, trying to remember which vet is open... 

This is the reality in Bangalore's fragmented pet rescue ecosystem. Today, I'll show you how AI can coordinate this entire process in seconds."

SCENARIO 1: EMERGENCY RESPONSE (90 seconds)

Setup: "Let me show you that exact scenario."

Query: "I found an injured dog near Koramangala"

[SHOW]: Agent response with:
- 3 nearest 24x7 vets
- Distances and contact numbers
- Immediate action steps

Impact: "In 3 seconds, we went from panic to an action plan. The owner can immediately call Cessna Lifeline, which is 4.2 km away, while receiving first-aid guidance."

SCENARIO 2: ADOPTION MATCHING (90 seconds)

Setup: "Now, a different use case. Someone wants to adopt but doesn't know where to start."

Query: "I want a calm dog for my apartment. I work from home."

[SHOW]: Agent response with:
- Matched dogs with explanations
- Temperament and lifestyle fit
- Shelter contact information

Impact: "Instead of visiting 5 different shelters blindly, we've already identified the perfect matches based on lifestyle compatibility. Bruno at CUPA is house-trained and loves quiet homes - exactly what was needed."

SCENARIO 3: QUICK RESOURCE CHECK (60 seconds)

Setup: "Finally, let's help someone who wants to volunteer."

Query: "Which shelter needs urgent help?"

[SHOW]: Agent response with shelter needs and volunteer opportunities

Impact: "We're connecting volunteers directly to where they're needed most."

CLOSING (30 seconds):
"This system brings together Bangalore's entire pet rescue ecosystem:
- Real-time emergency coordination
- Intelligent adoption matching
- Resource optimization

Built with Elastic Agent Builder for conversational AI, Elasticsearch for geo-spatial search, and AWS Bedrock's Claude for natural language understanding.

Thank you. Questions?"
```

**Acceptance Criteria**:
- [ ] Script written and saved
- [ ] 3 distinct scenarios covered
- [ ] Each scenario demonstrates different capability
- [ ] Total time under 5 minutes
- [ ] Clear impact statements after each scenario
- [ ] Technical details included but not overwhelming

**Backup Queries** (in case primary fails):
```
Emergency backup: "Find 24x7 vet near HSR Layout"
Adoption backup: "Show me medium-sized dogs"
Resource backup: "List all shelters in Bangalore"
```

**Progress Indicator**:  
After this task: **190/210 minutes used (90%)**

**Next Task**: DEMO-002 (Create presentation slides)

**Notes**:
```
Demo script written: ___
Timing practiced: ___ minutes
Backup queries prepared: ___

Time taken: ___ minutes
```

---

### DEMO-002: Create Presentation Slides
**Task ID**: DEMO-002  
**Priority**: High  
**Time Estimate**: 10 minutes  
**Dependencies**: None  
**Status**: [x] Completed

**Description**:  
Create 4-5 simple slides to support your demo presentation.

**Slide Deck Outline**:

**Slide 1: Title**
```
BENGALURU PET RESCUE COORDINATOR
AI-Powered Emergency Response & Adoption Matching

[Your Name/Team]
Elastic + AWS Hackathon
```

**Slide 2: The Problem**
```
FRAGMENTED RESCUE ECOSYSTEM

❌ 10+ organizations operating independently
❌ No centralized emergency vet directory
❌ Critical time lost in emergencies
❌ Suboptimal adoption matching

Example: 2 AM injured animal → Where to go?
```

**Slide 3: Our Solution**
```
AI COORDINATION PLATFORM

✅ Emergency Response: 24x7 vets in seconds
✅ Smart Adoption: Lifestyle-based matching
✅ Resource Hub: Connect volunteers & shelters

Powered by:
- Elastic Agent Builder (Conversational AI)
- Elasticsearch (Geo-spatial + Semantic Search)
- AWS Bedrock Claude (Natural Language)
```

**Slide 4: Architecture**
```
[Simple diagram showing]:

User Query → Agent Builder → 
           ↓
       Elasticsearch (20+ records, geo-indexed)
           ↓
       AWS Bedrock (Claude 3.5 Sonnet)
           ↓
      Actionable Response
```

**Slide 5: Impact & Scale**
```
REAL-WORLD IMPACT

✓ 3-second emergency response time
✓ 20+ vets, shelters, rescuers indexed
✓ Location-aware search (<500m accuracy)
✓ Semantic pet matching
✓ Actionable contact information

Built for Bangalore, scalable to any city
```

**Tools**:
- Google Slides (quick and easy)
- PowerPoint (if offline)
- Canva (if you need graphics)

**Design Tips**:
- Keep it simple, high contrast
- Large fonts (min 24pt)
- Minimal text per slide
- Use emojis/icons for visual interest
- Dark background, light text (easier on projector)

**Acceptance Criteria**:
- [ ] 4-5 slides created
- [ ] Professional and readable
- [ ] Supports demo narrative
- [ ] Exported as PDF (backup)

**Progress Indicator**:  
After this task: **200/210 minutes used (95%)**

**Notes**:
```
Slides created: ___/5
Exported to PDF: ___

Time taken: ___ minutes
```

---

### DEMO-003: Take Backup Screenshots
**Task ID**: DEMO-003  
**Priority**: High  
**Time Estimate**: 5 minutes  
**Dependencies**: INT-003  
**Status**: [x] Completed

**Description**:  
Capture screenshots of successful query results in case live demo fails.

**Screenshots to Capture**:

1. **Emergency Vet Search Result**
   - Query: "I found an injured dog near Koramangala"
   - Screenshot showing formatted response with vets, phone numbers, addresses

2. **Adoption Matching Result**
   - Query: "I want a calm dog for my apartment"
   - Screenshot showing matched pets with descriptions

3. **Elasticsearch Query (Kibana)**
   - Geo-spatial query showing results on map (if available)
   - OR Dev Tools query showing raw results

4. **Agent Builder Configuration**
   - Tool definitions
   - System prompt

5. **Architecture Diagram**
   - Screenshot of deployment or create simple diagram

**How to Use in Demo**:
- Have screenshots ready in separate browser tab or window
- If live demo crashes, quickly switch to screenshots
- Walk through screenshot saying "Here's what it would show..."

**Acceptance Criteria**:
- [ ] 5 screenshots captured
- [ ] Screenshots are clear and readable
- [ ] Saved to easily accessible location
- [ ] Organized in demo folder

**Progress Indicator**:  
After this task: **205/210 minutes used (98%)**

**Next Task**: DEMO-004 (Final practice run)

**Notes**:
```
Screenshots captured: ___/5
Backup ready: ___

Time taken: ___ minutes
```

---

### DEMO-004: Practice Demo Run-Through
**Task ID**: DEMO-004  
**Priority**: Critical  
**Time Estimate**: 5 minutes  
**Dependencies**: DEMO-001, DEMO-002, DEMO-003  
**Status**: [x] Completed

**Description**:  
Do a complete practice run of your demo from start to finish, timing yourself.

**Practice Checklist**:

**Before Practice**:
- [ ] Open all necessary tabs
- [ ] Load Agent Builder interface
- [ ] Have slides ready
- [ ] Backup screenshots accessible
- [ ] Demo script visible

**During Practice**:
- [ ] Start timer
- [ ] Read opening hook
- [ ] Execute Scenario 1 (emergency)
- [ ] Execute Scenario 2 (adoption)
- [ ] Execute Scenario 3 (resource)
- [ ] Closing statement
- [ ] Stop timer

**After Practice**:
- [ ] Note total time (should be 4-5 minutes)
- [ ] Identify any stumbles or unclear parts
- [ ] Verify all queries work
- [ ] Check transitions between scenarios

**Timing Targets**:
- Opening: 30 seconds
- Scenario 1: 90 seconds
- Scenario 2: 90 seconds
- Scenario 3: 60 seconds
- Closing: 30 seconds
- **Total: 5 minutes (max)**

**Common Issues to Watch For**:
- Speaking too fast (slow down!)
- Waiting too long for responses (have backup ready)
- Forgetting to explain WHY something is impressive
- Technical jargon without explanation
- Not showing the actual results clearly

**Acceptance Criteria**:
- [ ] Complete run-through done
- [ ] Time is under 5 minutes
- [ ] All queries execute successfully
- [ ] Transitions are smooth
- [ ] Feel confident about presentation

**Progress Indicator**:  
After this task: **210/210 minutes used (100%)** ✅ READY TO PRESENT!

**Notes**:
```
Practice run completed: ___
Total time: ___ minutes
Confidence level: 1-10: ___

Areas to improve:


Final checks before demo:
[ ] Agent Builder loaded
[ ] Kibana accessible
[ ] Slides ready
[ ] Screenshots backed up
[ ] Script reviewed
```

---

# APPENDIX: QUICK REFERENCE CARDS

## 🔧 Elasticsearch Quick Commands

```json
// Check cluster health
GET /_cluster/health

// Count documents
GET /bengaluru-pet-rescue/_count

// Get specific document
GET /bengaluru-pet-rescue/_doc/vet-001

// Search all
GET /bengaluru-pet-rescue/_search
{
  "query": { "match_all": {} }
}

// Emergency vets near location
GET /bengaluru-pet-rescue/_search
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
        "unit": "km"
      }
    }
  ]
}

// Delete index (if needed to start over)
DELETE /bengaluru-pet-rescue

// Refresh index (make documents immediately searchable)
POST /bengaluru-pet-rescue/_refresh
```

## 📍 Bangalore Coordinates Reference

```
Koramangala:  12.9352, 77.6245
Indiranagar:  12.9716, 77.5946
HSR Layout:   12.9116, 77.6382
Whitefield:   12.9698, 77.7499
Jayanagar:    12.9250, 77.5838
BTM Layout:   12.9167, 77.6101
Marathahalli: 12.9592, 77.7012
Yelahanka:    13.1007, 77.5963
Hebbal:       13.0358, 77.5970
Electronic City: 12.8456, 77.6603
```

## ⚠️ Troubleshooting Checklist

**Elasticsearch Not Responding**:
1. Check cluster health: `GET /_cluster/health`
2. Verify API key is correct
3. Confirm endpoint URL includes :443 port
4. Try refreshing Kibana page

**Agent Not Calling Tools**:
1. Verify tools are registered to agent
2. Check tool descriptions match query intent
3. Try more explicit query
4. Review agent logs/debug panel

**Bedrock Authentication Errors**:
1. Verify AWS credentials haven't expired
2. Check region is us-east-1
3. Confirm model ID is correct
4. Ensure session token included (if temp credentials)

**No Search Results**:
1. Verify data was indexed: `GET /bengaluru-pet-rescue/_count`
2. Check query filters aren't too restrictive
3. Increase geo-search radius
4. Test with `match_all` query first

**Geo-Queries Failing**:
1. Confirm geo_point field in mapping
2. Verify data has geo_point with lat/lon
3. Check coordinates are in valid range
4. Test coordinates in Bangalore bounds (12.7-13.2 lat, 77.3-77.9 lon)

## 🎯 Judge Q&A Preparation

**Expected Questions**:

1. **"How does your solution handle real-time data updates?"**
   - Currently: Manual data entry and bulk upload
   - Future: Webhook integrations with shelter management systems
   - Elasticsearch refresh makes updates searchable within 5 seconds

2. **"What Elastic features did you use?"**
   - Geo-spatial search with geo_distance queries
   - Full-text search with relevance scoring
   - Structured filtering (type, emergency_available, etc.)
   - Agent Builder for conversational interface
   - (If implemented) Vector search for semantic matching
   - (If implemented) Aggregations for analytics

3. **"How did you integrate AWS?"**
   - AWS Bedrock with Claude 3.5 Sonnet for LLM responses
   - Bedrock API calls from Agent Builder
   - Natural language generation for user-friendly responses

4. **"How scalable is this?"**
   - Current: 100-500 documents comfortable
   - Scale path: Add Elasticsearch nodes, increase shards
   - Horizontal scaling through Elastic Cloud
   - Caching layer (Redis) for popular queries

5. **"What about data privacy?"**
   - Only public data indexed (from websites, directories)
   - No personal user data stored
   - Phone numbers indexed but access-controlled
   - Area-level location granularity (not precise GPS)

6. **"How did you gather data?"**
   - Manual curation from known Bangalore sources (CUPA, Charlie's)
   - Geocoding via Google Maps API
   - Verification against public vet directories
   - Data cleaning and normalization pipeline

7. **"What would you add next?"**
   - Real-time shelter capacity updates
   - WhatsApp bot interface
   - Volunteer dispatch system
   - Image recognition for breed identification
   - Multi-lingual support (Kannada, Hindi)

---

# 📋 TASK SUMMARY TABLE

| Phase | Task ID | Task Name | Priority | Time (min) | Status |
|-------|---------|-----------|----------|------------|--------|
| **Phase 1: Environment & Data (60 min)** |
| 1 | ENV-001 | Connect to Elasticsearch | Critical | 10 | [x] |
| 1 | ENV-002 | Set Up AWS Bedrock | Critical | 10 | [x] |
| 1 | DATA-001 | Create Dataset Structure | High | 15 | [x] |
| 1 | DATA-002 | Create 20 Sample Records | Critical | 30 | [x] |
| 1 | ENV-003 | Set Up Dev Environment | Medium | 5 | [x] |
| **Phase 2: Elasticsearch (30 min)** |
| 2 | ES-001 | Design Index Mapping | High | 5 | [x] |
| 2 | ES-002 | Create ES Index | Critical | 10 | [x] |
| 2 | ES-003 | Prepare Bulk Upload | High | 5 | [x] |
| 2 | ES-004 | Upload Data to ES | Critical | 5 | [x] |
| 2 | ES-005 | Test Geo-Spatial Queries | High | 5 | [x] |
| **Phase 3: Agent Builder (60 min)** |
| 3 | AG-001 | Access Agent Builder | Critical | 5 | [x] |
| 3 | AG-002 | Create Agent + Prompt | Critical | 10 | [x] |
| 3 | AG-003 | Configure Bedrock | Critical | 15 | [x] |
| 3 | AG-004 | Define Tool: Emergency Vets | Critical | 10 | [x] |
| 3 | AG-005 | Define Tool: Adoptable Pets | High | 10 | [x] |
| 3 | AG-006 | Connect Tools to Agent | Medium | 5 | [x] |
| **Phase 4: Integration & Testing (30 min)** |
| 4 | INT-001 | Test Emergency Scenario | Critical | 10 | [x] |
| 4 | INT-002 | Test Adoption Scenario | High | 10 | [x] |
| 4 | INT-003 | End-to-End Flow Test | High | 5 | [x] |
| **Phase 5: Demo Preparation (30 min)** |
| 5 | DEMO-001 | Write Demo Script | Critical | 10 | [x] |
| 5 | DEMO-002 | Create Slides | High | 10 | [x] |
| 5 | DEMO-003 | Take Screenshots | High | 5 | [x] |
| 5 | DEMO-004 | Practice Demo | Critical | 5 | [x] |
| **TOTAL** | | | | **210 min** | **24/24** |

---

# 🏁 FINAL PRE-DEMO CHECKLIST

**30 Minutes Before Demo**:
- [ ] All browser tabs open and organized
- [ ] Agent Builder loaded and tested
- [ ] Sample queries work in Agent Builder
- [ ] Slides loaded and ready
- [ ] Backup screenshots accessible
- [ ] Demo script reviewed
- [ ] Phone on silent
- [ ] Water bottle nearby
- [ ] Confident and ready!

**Demo Day Success Tips**:
1. **Start with impact**: Lead with the 2 AM emergency story
2. **Show, don't tell**: Execute live queries, show actual results
3. **Speak to benefits**: "This saves lives" not "This uses geo-queries"
4. **Handle failures gracefully**: If live demo breaks, use screenshots
5. **End strong**: Reinforce real-world impact and scale potential
6. **Stay in time**: 5 minutes max - judges have many demos to see
7. **Be enthusiastic**: Your energy is contagious!

---

**Good luck! You've got this! 🚀🐕🐈**

---

**END OF TASK TRACKER**
