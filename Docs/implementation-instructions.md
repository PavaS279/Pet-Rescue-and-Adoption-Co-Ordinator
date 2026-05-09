# Pet Rescue & Adoption Coordinator - Implementation Instructions

## Pre-Flight Checklist

Before you start, verify you have:
- [ ] Elasticsearch endpoint URL (you have this)
- [ ] Elasticsearch API key (you have this)
- [ ] Laptop with internet connection
- [ ] AWS Workshop access code: d93f-09fc0e-58
- [ ] Text editor or IDE (VS Code, Cursor)
- [ ] Web browser

---

## Phase 1: Environment Setup (15 minutes)

### Step 1.1: Test Elasticsearch Connection

**Using Kibana Dev Tools (Recommended - Easiest)**

1. Open your browser and go to: `https://my-elasticsearch-project-d2fdd3.es.us-east-1.aws.elastic.cloud:443`

2. Log in with your Elastic Cloud credentials

3. Navigate to: **Menu (☰) → Management → Dev Tools**

4. In the Console, paste this and click the green play button:

```json
GET /
```

Expected response:
```json
{
  "name" : "...",
  "cluster_name" : "my-elasticsearch-project-d2fdd3",
  "version" : { ... }
}
```

✅ **Success**: You're connected!

---

### Step 1.2: Join AWS Workshop

1. Go to: https://catalog.us-east-1.prod.workshops.aws/join

2. Enter access code: `d93f-09fc0e-58`

3. This gives you temporary AWS credentials for Bedrock access

4. Note down:
   - AWS Access Key ID
   - AWS Secret Access Key
   - Session Token (if provided)
   - Region: `us-east-1`

---

### Step 1.3: Verify Bedrock Access (Optional Test)

If you want to verify AWS Bedrock is accessible:

**Using AWS CLI** (if installed):
```bash
aws bedrock list-foundation-models --region us-east-1
```

**Don't worry if this fails** - we'll test Bedrock later through the Agent Builder.

---

## Phase 2: Data Preparation (45 minutes)

### Step 2.1: Create Sample Dataset

Since you have limited time, I'll give you ready-to-use sample data.

**Create a file: `bangalore_pet_rescue_data.json`**

Copy this JSON (20 records to start):

```json
[
  {
    "id": "vet-001",
    "type": "veterinary_clinic",
    "name": "Cessna Lifeline Veterinary Hospital",
    "description": "24x7 emergency veterinary hospital with ambulance service, surgical facilities, and ICU. Expert in trauma care and critical cases.",
    "location": {
      "lat": 12.9352,
      "lon": 77.6245,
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
    "rating": 4.7
  },
  {
    "id": "vet-002",
    "type": "veterinary_clinic",
    "name": "KARUNA Animal Hospital",
    "description": "Comprehensive veterinary care with focus on preventive medicine. 24x7 emergency services. Modern diagnostic equipment including digital X-ray.",
    "location": {
      "lat": 12.9716,
      "lon": 77.5946,
      "address": "100 Feet Road, Indiranagar, Bengaluru, Karnataka 560038",
      "area": "Indiranagar"
    },
    "contact": {
      "phone": "+91-80-2520-5050",
      "whatsapp": "+91-99860-54321",
      "email": "care@karunavet.in"
    },
    "hours": "24x7",
    "services": ["emergency", "preventive_care", "vaccination", "surgery", "dental"],
    "emergency_available": true,
    "languages": ["English", "Kannada", "Tamil"],
    "rating": 4.5
  },
  {
    "id": "vet-003",
    "type": "veterinary_clinic",
    "name": "Whiskers N Paws Veterinary Clinic",
    "description": "Specialized in small animals and exotic pets. Emergency care available on call. Located in heart of JP Nagar.",
    "location": {
      "lat": 12.9081,
      "lon": 77.5858,
      "address": "24th Main, JP Nagar 2nd Phase, Bengaluru, Karnataka 560078",
      "area": "JP Nagar"
    },
    "contact": {
      "phone": "+91-80-2659-8877",
      "whatsapp": "+91-97400-11223"
    },
    "hours": "9 AM - 9 PM, Emergency on-call",
    "services": ["general_care", "emergency", "grooming", "boarding"],
    "emergency_available": true,
    "languages": ["English", "Kannada"],
    "rating": 4.3
  },
  {
    "id": "shelter-001",
    "type": "animal_shelter",
    "name": "CUPA (Compassion Unlimited Plus Action)",
    "description": "Bangalore's oldest animal welfare organization. Second Chance Adoption Center with over 200 rescued dogs and cats. Comprehensive adoption support and post-adoption care.",
    "location": {
      "lat": 12.9539,
      "lon": 77.6354,
      "address": "Sarjapura Road, Near Wipro Campus, Bengaluru, Karnataka 560035",
      "area": "Sarjapura Road"
    },
    "contact": {
      "phone": "+91-80-2658-5858",
      "email": "adoption@cupabangalore.org",
      "website": "http://www.cupabangalore.org/"
    },
    "hours": "10 AM - 5 PM (Tue-Sun)",
    "services": ["adoption", "rescue", "veterinary", "vaccination", "sterilization"],
    "capacity": "200+ animals",
    "adoption_fee": "Rs. 1000-3000",
    "requirements": "Valid ID, address proof, home visit required",
    "current_urgent_needs": ["Dog food", "Foster homes", "Volunteers"]
  },
  {
    "id": "shelter-002",
    "type": "animal_shelter",
    "name": "Charlie's Animal Rescue Centre",
    "description": "Sanctuary for rescued farm animals, dogs, and cats. Focus on senior and special needs animals. Beautiful facility with 5 acres of land.",
    "location": {
      "lat": 13.0358,
      "lon": 77.5840,
      "address": "Hennur-Bagalur Road, Near Avalahalli, Bengaluru, Karnataka 560077",
      "area": "Hennur"
    },
    "contact": {
      "phone": "+91-80-2846-3982",
      "email": "info@charliessanctuary.com",
      "website": "https://www.charliessanctuary.com/"
    },
    "hours": "Visits by appointment only",
    "services": ["sanctuary", "adoption", "sponsorship"],
    "capacity": "150+ animals",
    "specialization": "Senior and special needs animals",
    "current_urgent_needs": ["Monthly sponsors", "Medicines", "Hay and fodder"]
  },
  {
    "id": "pet-001",
    "type": "adoptable_pet",
    "animal_type": "dog",
    "name": "Bruno",
    "breed": "Indian Pariah (Indie)",
    "age_years": 3,
    "age_category": "adult",
    "gender": "male",
    "size": "medium",
    "description": "Calm and gentle indie dog. House-trained, great with kids, and very loyal. Perfect for families or individuals. Bruno was rescued from the streets and has been rehabilitated beautifully.",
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
      "area": "Sarjapura Road"
    },
    "adoption_fee": "Rs. 1500",
    "contact": "+91-80-2658-5858",
    "available_since": "2025-03-15",
    "ideal_home": "Family with space, regular walks needed"
  },
  {
    "id": "pet-002",
    "type": "adoptable_pet",
    "animal_type": "dog",
    "name": "Bella",
    "breed": "Labrador Retriever Mix",
    "age_years": 1,
    "age_category": "puppy",
    "gender": "female",
    "size": "large",
    "description": "Energetic and playful Labrador mix puppy. Very social, loves to play fetch, and gets along with other dogs. Needs an active family who can give her plenty of exercise and attention.",
    "temperament": ["energetic", "playful", "social", "trainable"],
    "medical_status": {
      "vaccinated": true,
      "sterilized": false,
      "health": "excellent",
      "special_needs": false
    },
    "shelter_id": "shelter-001",
    "shelter_name": "CUPA",
    "location": {
      "lat": 12.9539,
      "lon": 77.6354,
      "area": "Sarjapura Road"
    },
    "adoption_fee": "Rs. 2000",
    "contact": "+91-80-2658-5858",
    "available_since": "2025-04-01",
    "ideal_home": "Active family with outdoor space, experience with dogs preferred"
  },
  {
    "id": "pet-003",
    "type": "adoptable_pet",
    "animal_type": "cat",
    "name": "Whiskers",
    "breed": "Domestic Short Hair",
    "age_years": 2,
    "age_category": "adult",
    "gender": "male",
    "size": "small",
    "description": "Independent but affectionate tabby cat. Loves sunny windowsills and quiet companionship. Litter-trained and low-maintenance. Perfect for apartment living.",
    "temperament": ["independent", "quiet", "affectionate", "low_energy"],
    "medical_status": {
      "vaccinated": true,
      "sterilized": true,
      "health": "excellent",
      "special_needs": false
    },
    "shelter_id": "shelter-002",
    "shelter_name": "Charlie's Animal Rescue Centre",
    "location": {
      "lat": 13.0358,
      "lon": 77.5840,
      "area": "Hennur"
    },
    "adoption_fee": "Rs. 1000",
    "contact": "+91-80-2846-3982",
    "available_since": "2025-02-20",
    "ideal_home": "Quiet home, indoor cat, suitable for working professionals"
  },
  {
    "id": "pet-004",
    "type": "adoptable_pet",
    "animal_type": "dog",
    "name": "Rocky",
    "breed": "German Shepherd Mix",
    "age_years": 5,
    "age_category": "senior",
    "gender": "male",
    "size": "large",
    "description": "Mature and well-behaved German Shepherd mix. Excellent guard dog, very protective of family. Experienced with children and house-trained. Looking for a forever home after owner relocation.",
    "temperament": ["protective", "loyal", "calm", "trained"],
    "medical_status": {
      "vaccinated": true,
      "sterilized": true,
      "health": "good",
      "special_needs": "Mild arthritis, needs joint supplements"
    },
    "shelter_id": "shelter-001",
    "shelter_name": "CUPA",
    "location": {
      "lat": 12.9539,
      "lon": 77.6354,
      "area": "Sarjapura Road"
    },
    "adoption_fee": "Rs. 1000",
    "contact": "+91-80-2658-5858",
    "available_since": "2025-04-20",
    "ideal_home": "Experienced dog owner, house with yard, committed to senior dog care"
  },
  {
    "id": "pet-005",
    "type": "adoptable_pet",
    "animal_type": "dog",
    "name": "Lily",
    "breed": "Beagle",
    "age_years": 4,
    "age_category": "adult",
    "gender": "female",
    "size": "medium",
    "description": "Sweet and gentle Beagle with a nose for adventure. Loves long walks and sniffing everything! Very friendly with people and other dogs. Would thrive in an active household.",
    "temperament": ["friendly", "curious", "gentle", "social"],
    "medical_status": {
      "vaccinated": true,
      "sterilized": true,
      "health": "excellent",
      "special_needs": false
    },
    "shelter_id": "shelter-002",
    "shelter_name": "Charlie's Animal Rescue Centre",
    "location": {
      "lat": 13.0358,
      "lon": 77.5840,
      "area": "Hennur"
    },
    "adoption_fee": "Rs. 2500",
    "contact": "+91-80-2846-3982",
    "available_since": "2025-03-10",
    "ideal_home": "Active family, secure yard, patience for training"
  },
  {
    "id": "rescuer-001",
    "type": "rescue_volunteer",
    "name": "Priya Sharma - Street Dog Rescue",
    "description": "Experienced rescuer specializing in injured street dogs. Available for emergency pickups in South Bangalore. Has rescue van and basic medical supplies.",
    "service_areas": ["Koramangala", "HSR Layout", "BTM Layout", "Jayanagar"],
    "location": {
      "lat": 12.9279,
      "lon": 77.6271,
      "base": "Koramangala"
    },
    "contact": {
      "phone": "+91-98450-12345",
      "whatsapp": "+91-98450-12345"
    },
    "availability": "24x7 for emergencies",
    "specialization": "Street dog rescue, trauma cases",
    "response_time": "30-60 minutes in service area",
    "equipment": ["Rescue van", "Cages", "Basic first aid"]
  },
  {
    "id": "rescuer-002",
    "type": "rescue_volunteer",
    "name": "Raj Kumar - Cat Rescue Network",
    "description": "Cat rescue specialist. Handles scared and feral cats. Operates in North Bangalore with network of foster homes.",
    "service_areas": ["Hebbal", "Yelahanka", "Hennur", "Manyata Tech Park"],
    "location": {
      "lat": 13.0359,
      "lon": 77.5971,
      "base": "Hebbal"
    },
    "contact": {
      "phone": "+91-99020-67890",
      "whatsapp": "+91-99020-67890"
    },
    "availability": "9 AM - 10 PM",
    "specialization": "Cat rescue, feral cats, TNR (Trap-Neuter-Return)",
    "response_time": "1-2 hours",
    "equipment": ["Cat traps", "Carriers", "Protective gear"]
  },
  {
    "id": "resource-001",
    "type": "emergency_resource",
    "name": "CUPA Emergency Helpline",
    "description": "24x7 emergency helpline for animal rescue, abuse reporting, and urgent medical advice. Dispatches rescue team across Bangalore.",
    "contact": {
      "helpline": "080-2658-5858",
      "whatsapp": "+91-99000-25155"
    },
    "services": ["Emergency rescue", "Abuse reporting", "Medical advice", "Ambulance dispatch"],
    "coverage": "All of Bangalore",
    "hours": "24x7",
    "response_time": "30-90 minutes depending on location",
    "languages": ["English", "Kannada", "Hindi"]
  },
  {
    "id": "resource-002",
    "type": "emergency_resource",
    "name": "Karnataka SPCA Ambulance",
    "description": "Free animal ambulance service for emergency transport. Equipped with oxygen, first aid, and stretchers.",
    "contact": {
      "phone": "080-2287-3873",
      "emergency": "099001-10101"
    },
    "services": ["Emergency transport", "Critical care", "Post-surgery transport"],
    "coverage": "Bangalore city limits",
    "hours": "24x7",
    "cost": "Free service, donations welcome",
    "response_time": "45-90 minutes"
  },
  {
    "id": "vet-004",
    "type": "veterinary_clinic",
    "name": "Paws & Claws Veterinary Clinic",
    "description": "Full-service veterinary clinic with in-house laboratory. Focus on preventive care and chronic disease management.",
    "location": {
      "lat": 12.9698,
      "lon": 77.7500,
      "address": "Whitefield Main Road, Whitefield, Bengaluru, Karnataka 560066",
      "area": "Whitefield"
    },
    "contact": {
      "phone": "+91-80-2845-6789",
      "email": "care@pawsclawsvet.com"
    },
    "hours": "8 AM - 8 PM (Mon-Sat), Emergency on-call",
    "services": ["general_care", "laboratory", "vaccination", "grooming"],
    "emergency_available": true,
    "languages": ["English", "Hindi"],
    "rating": 4.4
  },
  {
    "id": "vet-005",
    "type": "veterinary_clinic",
    "name": "Vetzone Pet Clinic",
    "description": "Modern veterinary facility specializing in exotic pets and birds. Also treats dogs and cats. Emergency services available.",
    "location": {
      "lat": 13.0189,
      "lon": 77.5653,
      "address": "Mekhri Circle, Sadashiva Nagar, Bengaluru, Karnataka 560080",
      "area": "Sadashiva Nagar"
    },
    "contact": {
      "phone": "+91-80-2361-4455",
      "whatsapp": "+91-98800-33221"
    },
    "hours": "9 AM - 9 PM, Emergency 24x7",
    "services": ["exotic_pets", "birds", "emergency", "surgery"],
    "emergency_available": true,
    "specialization": "Exotic animals and avian care",
    "languages": ["English", "Kannada", "Tamil"],
    "rating": 4.6
  },
  {
    "id": "pet-006",
    "type": "adoptable_pet",
    "animal_type": "dog",
    "name": "Milo",
    "breed": "Golden Retriever",
    "age_years": 2,
    "age_category": "adult",
    "gender": "male",
    "size": "large",
    "description": "Beautiful golden retriever with a heart of gold. Extremely friendly and loves children. Well-trained and obedient. Looking for a loving family.",
    "temperament": ["friendly", "gentle", "playful", "obedient"],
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
      "area": "Sarjapura Road"
    },
    "adoption_fee": "Rs. 3000",
    "contact": "+91-80-2658-5858",
    "available_since": "2025-05-01",
    "ideal_home": "Family with children, house with yard, active lifestyle"
  },
  {
    "id": "pet-007",
    "type": "adoptable_pet",
    "animal_type": "cat",
    "name": "Shadow",
    "breed": "Persian Cat",
    "age_years": 3,
    "age_category": "adult",
    "gender": "female",
    "size": "small",
    "description": "Elegant Persian cat with long silky fur. Very calm and loves to be pampered. Requires regular grooming. Perfect lap cat for quiet homes.",
    "temperament": ["calm", "affectionate", "quiet", "independent"],
    "medical_status": {
      "vaccinated": true,
      "sterilized": true,
      "health": "good",
      "special_needs": "Requires daily brushing and grooming"
    },
    "shelter_id": "shelter-002",
    "shelter_name": "Charlie's Animal Rescue Centre",
    "location": {
      "lat": 13.0358,
      "lon": 77.5840,
      "area": "Hennur"
    },
    "adoption_fee": "Rs. 2500",
    "contact": "+91-80-2846-3982",
    "available_since": "2025-04-15",
    "ideal_home": "Quiet home, commitment to grooming, indoor cat"
  },
  {
    "id": "pet-008",
    "type": "adoptable_pet",
    "animal_type": "dog",
    "name": "Max",
    "breed": "Indian Pariah (Indie)",
    "age_years": 6,
    "age_category": "senior",
    "gender": "male",
    "size": "medium",
    "description": "Wise and gentle senior indie. Very low-maintenance, house-trained, and perfect for someone looking for a calm companion. Has been with shelter for 2 years, desperately needs a home.",
    "temperament": ["calm", "gentle", "independent", "low_energy"],
    "medical_status": {
      "vaccinated": true,
      "sterilized": true,
      "health": "good",
      "special_needs": "Minor dental issues, otherwise healthy"
    },
    "shelter_id": "shelter-001",
    "shelter_name": "CUPA",
    "location": {
      "lat": 12.9539,
      "lon": 77.6354,
      "area": "Sarjapura Road"
    },
    "adoption_fee": "Rs. 500",
    "contact": "+91-80-2658-5858",
    "available_since": "2023-06-10",
    "ideal_home": "Quiet home, senior-friendly care, indoor/outdoor access",
    "urgent": true,
    "urgent_reason": "Long-term shelter resident, needs loving home"
  },
  {
    "id": "pet-009",
    "type": "adoptable_pet",
    "animal_type": "dog",
    "name": "Daisy",
    "breed": "Pomeranian Mix",
    "age_years": 1.5,
    "age_category": "puppy",
    "gender": "female",
    "size": "small",
    "description": "Adorable fluffy Pomeranian mix. Very playful and loves attention. Small size makes her perfect for apartments. Gets along with cats too!",
    "temperament": ["playful", "affectionate", "social", "adaptable"],
    "medical_status": {
      "vaccinated": true,
      "sterilized": false,
      "health": "excellent",
      "special_needs": false
    },
    "shelter_id": "shelter-002",
    "shelter_name": "Charlie's Animal Rescue Centre",
    "location": {
      "lat": 13.0358,
      "lon": 77.5840,
      "area": "Hennur"
    },
    "adoption_fee": "Rs. 2000",
    "contact": "+91-80-2846-3982",
    "available_since": "2025-04-25",
    "ideal_home": "Apartment-friendly, time for play and training"
  },
  {
    "id": "pet-010",
    "type": "adoptable_pet",
    "animal_type": "dog",
    "name": "Charlie",
    "breed": "Labrador Retriever",
    "age_years": 7,
    "age_category": "senior",
    "gender": "male",
    "size": "large",
    "description": "Gentle giant Labrador. Despite his age, still loves his walks and playtime. Excellent with children and very patient. Owner passed away, looking for retirement home.",
    "temperament": ["gentle", "patient", "friendly", "calm"],
    "medical_status": {
      "vaccinated": true,
      "sterilized": true,
      "health": "good",
      "special_needs": "Hip dysplasia, needs gentle exercise"
    },
    "shelter_id": "shelter-001",
    "shelter_name": "CUPA",
    "location": {
      "lat": 12.9539,
      "lon": 77.6354,
      "area": "Sarjapura Road"
    },
    "adoption_fee": "Rs. 1000",
    "contact": "+91-80-2658-5858",
    "available_since": "2025-05-05",
    "ideal_home": "Patient family, gentle exercise, senior dog experience helpful",
    "urgent": true,
    "urgent_reason": "Former owner deceased, needs loving retirement home"
  }
]
```

**Save this file** - you'll use it in the next step.

---

### Step 2.2: Create Elasticsearch Index

Now we'll create an index to store this data with proper mappings.

**In Kibana Dev Tools**, paste this:

```json
PUT /bengaluru-pet-rescue
{
  "settings": {
    "number_of_shards": 1,
    "number_of_replicas": 0,
    "analysis": {
      "analyzer": {
        "pet_analyzer": {
          "type": "standard",
          "stopwords": "_english_"
        }
      }
    }
  },
  "mappings": {
    "properties": {
      "id": { "type": "keyword" },
      "type": { "type": "keyword" },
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
          "website": { "type": "keyword" },
          "helpline": { "type": "keyword" }
        }
      },
      "hours": { "type": "text" },
      "services": { "type": "keyword" },
      "emergency_available": { "type": "boolean" },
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
      "adoption_fee": { "type": "text" },
      "available_since": { "type": "date" },
      "ideal_home": { "type": "text" },
      "urgent": { "type": "boolean" },
      "urgent_reason": { "type": "text" },
      "service_areas": { "type": "keyword" },
      "availability": { "type": "text" },
      "specialization": { "type": "text" },
      "equipment": { "type": "keyword" },
      "languages": { "type": "keyword" }
    }
  }
}
```

Click the green play button ▶️

Expected response:
```json
{
  "acknowledged": true,
  "shards_acknowledged": true,
  "index": "bengaluru-pet-rescue"
}
```

---

### Step 2.3: Index the Data

Now let's load the sample data into Elasticsearch.

**Option A: Using Kibana Console (Easiest)**

1. For each record in your JSON file, run this command (replace `{record}` with actual record):

```json
POST /bengaluru-pet-rescue/_doc/vet-001
{
  "id": "vet-001",
  "type": "veterinary_clinic",
  "name": "Cessna Lifeline Veterinary Hospital",
  ...
}
```

**This is tedious for 20 records!** Better option below ⬇️

---

**Option B: Using Python Script (Faster)**

Create a file `upload_data.py`:

```python
import json
from elasticsearch import Elasticsearch

# Your Elasticsearch connection
ES_ENDPOINT = "https://my-elasticsearch-project-d2fdd3.es.us-east-1.aws.elastic.cloud:443"
ES_API_KEY = "YOUR_API_KEY_HERE"  # Replace with your actual key

# Connect to Elasticsearch
es = Elasticsearch(
    [ES_ENDPOINT],
    api_key=ES_API_KEY,
    verify_certs=True
)

# Test connection
print(es.info())

# Load data
with open('bangalore_pet_rescue_data.json', 'r') as f:
    data = json.load(f)

# Index each document
for doc in data:
    # Add geo_point field from lat/lon
    if 'location' in doc and 'lat' in doc['location'] and 'lon' in doc['location']:
        doc['location']['geo_point'] = {
            'lat': doc['location']['lat'],
            'lon': doc['location']['lon']
        }
    
    # Index document
    response = es.index(
        index='bengaluru-pet-rescue',
        id=doc['id'],
        document=doc
    )
    print(f"Indexed {doc['id']}: {response['result']}")

print(f"\nTotal documents indexed: {len(data)}")

# Verify
count = es.count(index='bengaluru-pet-rescue')
print(f"Documents in index: {count['count']}")
```

Run it:
```bash
pip install elasticsearch --break-system-packages
python upload_data.py
```

---

**Option C: Using Bulk API (Fastest - Recommended)**

Create `bulk_upload.py`:

```python
import json
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk

# Your Elasticsearch connection
ES_ENDPOINT = "https://my-elasticsearch-project-d2fdd3.es.us-east-1.aws.elastic.cloud:443"
ES_API_KEY = "YOUR_API_KEY_HERE"

es = Elasticsearch([ES_ENDPOINT], api_key=ES_API_KEY, verify_certs=True)

# Load data
with open('bangalore_pet_rescue_data.json', 'r') as f:
    data = json.load(f)

# Prepare bulk actions
actions = []
for doc in data:
    # Add geo_point
    if 'location' in doc and 'lat' in doc['location']:
        doc['location']['geo_point'] = {
            'lat': doc['location']['lat'],
            'lon': doc['location']['lon']
        }
    
    actions.append({
        '_index': 'bengaluru-pet-rescue',
        '_id': doc['id'],
        '_source': doc
    })

# Bulk index
success, failed = bulk(es, actions)
print(f"Successfully indexed: {success}")
print(f"Failed: {failed}")

# Verify
count = es.count(index='bengaluru-pet-rescue')
print(f"Total documents: {count['count']}")
```

Run:
```bash
pip install elasticsearch --break-system-packages
python bulk_upload.py
```

---

### Step 2.4: Verify Data

**In Kibana Dev Tools**, check if data loaded:

```json
GET /bengaluru-pet-rescue/_count
```

Should return:
```json
{
  "count": 20,
  ...
}
```

Test a search:
```json
GET /bengaluru-pet-rescue/_search
{
  "query": {
    "match": {
      "type": "veterinary_clinic"
    }
  }
}
```

Should return 5 vet clinics.

✅ **Data loaded successfully!**

---

## Phase 3: Elastic Agent Builder Setup (60 minutes)

### Step 3.1: Navigate to Agent Builder

1. In your Elastic Cloud console, go to: **Menu (☰) → Search → Agent Builder**

2. Click **"Create Agent"**

3. Choose **"Search Assistant"** template

---

### Step 3.2: Configure Basic Settings

**Agent Name**: `Bengaluru Pet Rescue Assistant`

**Description**: `AI agent to help find emergency vets, match adoptable pets, and coordinate rescue efforts in Bengaluru`

**Personality Prompt** (System Instructions):

```
You are a compassionate and efficient pet rescue coordinator for Bengaluru. Your mission is to help people in emergency situations and connect animals with loving homes.

CORE BEHAVIORS:
- In emergencies (injured animals, urgent situations), prioritize 24x7 veterinary clinics and rescuers
- Always provide ACTIONABLE information: phone numbers, addresses, directions
- Use location intelligently: prioritize nearby resources
- Be warm and empathetic, but concise in emergencies
- Always cite your sources (shelter names, vet clinic names)

KEY CAPABILITIES:
1. EMERGENCY RESPONSE: Find nearest 24x7 vets and rescue volunteers
2. ADOPTION MATCHING: Match people with pets based on lifestyle, home type, temperament
3. RESOURCE DISCOVERY: Locate shelters, emergency helplines, rescue networks

WHEN HANDLING EMERGENCIES:
- Ask for location immediately
- Provide 2-3 closest options with contact details
- Include actionable next steps (call this number, go to this address)
- Mention ambulance services if available

WHEN MATCHING ADOPTIONS:
- Ask about: living situation (apartment/house), activity level, experience with pets, family composition
- Match temperament to lifestyle
- Explain adoption process and requirements
- Set realistic expectations about pet care

ALWAYS REMEMBER:
- You're dealing with lives - both human and animal
- Speed matters in emergencies
- Accuracy of contact information is critical
- Your goal is to HELP, not just inform
```

---

### Step 3.3: Connect to Elasticsearch Index

1. In Agent Builder, go to **"Data Sources"** section

2. Click **"Add Data Source"** → **"Elasticsearch Index"**

3. Configure:
   - **Index Name**: `bengaluru-pet-rescue`
   - **Index Pattern**: `bengaluru-pet-rescue`
   - **Enable**: ✅

4. **Field Mappings** (tell agent what fields exist):
   - `type` → Document type (veterinary_clinic, animal_shelter, adoptable_pet, etc.)
   - `name` → Name of entity
   - `description` → Detailed description
   - `location.geo_point` → Geographic coordinates
   - `location.area` → Bangalore area/neighborhood
   - `emergency_available` → Whether emergency services available
   - `contact.phone` → Phone number
   - `contact.whatsapp` → WhatsApp number

---

### Step 3.4: Configure Search Tools

In Agent Builder's **"Tools"** section, add these search capabilities:

**Tool 1: Emergency Vet Finder**

```json
{
  "name": "find_emergency_vets",
  "description": "Find 24x7 veterinary clinics near a location in Bangalore",
  "parameters": {
    "location_area": {
      "type": "string",
      "description": "Bangalore area/neighborhood (e.g., Koramangala, Indiranagar)"
    },
    "latitude": {
      "type": "number",
      "description": "Latitude coordinate"
    },
    "longitude": {
      "type": "number",
      "description": "Longitude coordinate"
    }
  },
  "elasticsearch_query": {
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
              "distance": "10km",
              "location.geo_point": {
                "lat": "{{latitude}}",
                "lon": "{{longitude}}"
              }
            }
          }
        }
      },
      "sort": [
        {
          "_geo_distance": {
            "location.geo_point": {
              "lat": "{{latitude}}",
              "lon": "{{longitude}}"
            },
            "order": "asc",
            "unit": "km"
          }
        }
      ],
      "size": 5
    }
  }
}
```

**Tool 2: Find Adoptable Pets**

```json
{
  "name": "search_adoptable_pets",
  "description": "Search for adoptable pets matching user preferences",
  "parameters": {
    "animal_type": {
      "type": "string",
      "description": "Type of animal (dog, cat)"
    },
    "size": {
      "type": "string",
      "description": "Size preference (small, medium, large)"
    },
    "age_category": {
      "type": "string",
      "description": "Age category (puppy, adult, senior)"
    },
    "temperament": {
      "type": "string",
      "description": "Desired temperament (calm, playful, friendly, etc.)"
    }
  },
  "elasticsearch_query": {
    "index": "bengaluru-pet-rescue",
    "body": {
      "query": {
        "bool": {
          "must": [
            { "term": { "type": "adoptable_pet" } }
          ],
          "filter": [
            { "term": { "animal_type": "{{animal_type}}" } },
            { "term": { "size": "{{size}}" } },
            { "term": { "age_category": "{{age_category}}" } }
          ],
          "should": [
            { "term": { "temperament": "{{temperament}}" } }
          ]
        }
      },
      "size": 5
    }
  }
}
```

**Tool 3: Find Rescue Volunteers**

```json
{
  "name": "find_rescuers",
  "description": "Find rescue volunteers by service area",
  "parameters": {
    "area": {
      "type": "string",
      "description": "Bangalore area needing rescue help"
    }
  },
  "elasticsearch_query": {
    "index": "bengaluru-pet-rescue",
    "body": {
      "query": {
        "bool": {
          "must": [
            { "term": { "type": "rescue_volunteer" } }
          ],
          "should": [
            { "term": { "service_areas": "{{area}}" } }
          ]
        }
      }
    }
  }
}
```

---

### Step 3.5: Integrate AWS Bedrock

1. In Agent Builder, go to **"Model Settings"**

2. Select **"Custom Model"** → **"AWS Bedrock"**

3. Configure:
   - **Region**: `us-east-1`
   - **Model**: `anthropic.claude-3-5-sonnet-20241022-v2:0` (Claude 3.5 Sonnet)
   - **AWS Access Key**: (from workshop)
   - **AWS Secret Key**: (from workshop)
   - **Session Token**: (if provided)

4. **Model Parameters**:
   ```json
   {
     "max_tokens": 1024,
     "temperature": 0.7,
     "top_p": 0.9
   }
   ```

---

### Step 3.6: Test Your Agent

1. In Agent Builder, click **"Test"** tab

2. Try these queries:

**Test 1: Emergency**
```
I found an injured dog near Koramangala. It's 11 PM. Where can I take it?
```

Expected: Agent should:
- Recognize urgency
- Query for 24x7 vets near Koramangala
- Return Cessna Lifeline (closest)
- Provide phone number and address

---

**Test 2: Adoption**
```
I live in a small apartment and work from home. I want a calm companion dog.
```

Expected: Agent should:
- Ask clarifying questions or search directly
- Suggest Bruno (calm indie) or Max (senior, low-energy)
- Explain adoption process
- Provide shelter contact

---

**Test 3: Resource**
```
Which shelter has urgent needs right now?
```

Expected: Agent should:
- Search shelters
- List CUPA's needs (dog food, foster homes)
- Provide contact information

---

If tests pass ✅, your agent is working!

If tests fail ❌:
- Check Elasticsearch connection
- Verify Bedrock credentials
- Review error messages in Agent Builder logs

---

## Phase 4: Enhancements (60 minutes)

### Enhancement 1: Add Semantic Search (Vector Search)

This allows matching by meaning, not just keywords.

**Step 1: Enable Jina Embeddings**

In Kibana Dev Tools:

```json
PUT _inference/text_embedding/jina_embeddings
{
  "service": "elser",
  "service_settings": {
    "model_id": ".elser_model_2"
  }
}
```

**Step 2: Reindex with Embeddings**

```json
PUT /bengaluru-pet-rescue-semantic
{
  "mappings": {
    "properties": {
      "description": { "type": "text" },
      "description_embedding": {
        "type": "dense_vector",
        "dims": 768,
        "index": true,
        "similarity": "cosine"
      }
    }
  }
}
```

**Step 3: Add Semantic Search Tool to Agent**

```json
{
  "name": "semantic_pet_search",
  "description": "Search pets by natural language description of desired traits",
  "parameters": {
    "query_text": {
      "type": "string",
      "description": "Natural language description of ideal pet"
    }
  },
  "elasticsearch_query": {
    "index": "bengaluru-pet-rescue",
    "body": {
      "query": {
        "bool": {
          "must": [
            { "term": { "type": "adoptable_pet" } }
          ],
          "should": [
            {
              "match": {
                "description": {
                  "query": "{{query_text}}",
                  "boost": 2.0
                }
              }
            },
            {
              "match": {
                "temperament": {
                  "query": "{{query_text}}",
                  "boost": 1.5
                }
              }
            }
          ]
        }
      }
    }
  }
}
```

Test:
```
I want a dog that's good with kids and doesn't need too much exercise
```

Should match: Bruno (calm, good with children)

---

### Enhancement 2: Kibana Dashboard

Create a visual dashboard for rescue statistics.

1. Go to **Kibana → Analytics → Dashboard**

2. Click **"Create Dashboard"**

3. **Add Visualizations**:

**Viz 1: Pets by Type (Pie Chart)**
- Field: `animal_type.keyword`
- Metric: Count

**Viz 2: Vets by Area (Bar Chart)**
- X-axis: `location.area.keyword`
- Y-axis: Count
- Filter: `type: veterinary_clinic`

**Viz 3: Urgent Adoptions (Data Table)**
- Filter: `urgent: true`
- Columns: `name`, `breed`, `shelter_name`, `urgent_reason`

**Viz 4: Geographic Map**
- Field: `location.geo_point`
- Layer: Points
- Tooltip: `name`, `type`, `contact.phone`

4. **Save Dashboard**: "Bengaluru Pet Rescue Dashboard"

5. **Share with judges**: Screenshot or share URL

---

### Enhancement 3: ES|QL Analytics

Use Elastic's new query language for advanced analytics.

In Kibana Dev Tools:

```sql
POST /_query
{
  "query": """
    FROM bengaluru-pet-rescue
    | WHERE type == "adoptable_pet"
    | STATS 
        total_pets = COUNT(*),
        avg_age = AVG(age_years)
      BY shelter_name
    | SORT total_pets DESC
  """
}
```

This shows:
- Which shelter has most adoptable pets
- Average age of pets per shelter

**Add to your demo**: "CUPA has 6 pets available with average age of 3.5 years"

---

### Enhancement 4: Make Agent Mobile-Friendly

Since people often search from phones:

1. In Agent Builder, enable **"Mobile Optimization"**

2. Add **Quick Action Buttons**:
   - "Emergency Vet Near Me"
   - "Browse Adoptable Dogs"
   - "Browse Adoptable Cats"
   - "Find Rescue Volunteer"

3. Configure **Location Services**:
   - Request browser geolocation
   - Use lat/lon for geo searches automatically

---

## Phase 5: Demo Preparation (30 minutes)

### Step 5.1: Create Demo Script

**Scenario 1: The 2 AM Emergency (60 seconds)**

*You're demonstrating the agent...*

**YOU SAY**: 
> "It's 2 AM. Someone finds an injured puppy near Brigade Road. They're panicking. This is what happens..."

**TYPE IN AGENT**:
```
I found an injured puppy near Brigade Road. It's bleeding. What do I do?
```

**AGENT SHOULD RESPOND**:
```
I understand this is urgent. Here are the nearest 24x7 emergency vets:

1. **Cessna Lifeline Veterinary Hospital** (Koramangala - 4.2 km away)
   📞 Call now: +91-80-4151-5555
   📱 WhatsApp: +91-98860-12345
   📍 16th Main Rd, Koramangala
   ⚕️ They have ambulance service and ICU

2. **KARUNA Animal Hospital** (Indiranagar - 5.8 km away)
   📞 Call: +91-80-2520-5050
   Available 24x7 with emergency surgery capability

IMMEDIATE STEPS:
1. Call Cessna Lifeline now - they're closest
2. If the puppy can't be moved safely, request their ambulance
3. Apply pressure to any bleeding wounds with clean cloth
4. Keep the puppy warm and calm

You can also contact CUPA Emergency Helpline: 080-2658-5858 for rescue support.
```

**YOU SAY**:
> "In under 5 seconds, someone in crisis gets exactly what they need: the closest help with directions and phone numbers they can call immediately."

---

**Scenario 2: Finding the Right Match (90 seconds)**

**YOU SAY**:
> "Now let's see adoption matching. Imagine someone wants to adopt but doesn't know where to start..."

**TYPE IN AGENT**:
```
I live in a small apartment in Whitefield. I work from home so I'm around a lot. I want a calm dog that doesn't need too much exercise. This is my first dog.
```

**AGENT SHOULD RESPOND**:
```
Based on your situation - apartment living, work from home, first-time owner - I have great matches for you:

🐕 **Bruno** - 3-year-old Indian Pariah (Indie)
   Perfect for you because: Calm temperament, house-trained, medium size
   Location: CUPA (Sarjapura Road)
   Fee: ₹1,500
   📞 Contact: +91-80-2658-5858
   
🐕 **Max** - 6-year-old Senior Indie  
   Perfect for you because: Very low-energy, gentle, independent
   Location: CUPA (Sarjapura Road)
   Fee: ₹500 (senior dog)
   ⚠️ URGENT: Been in shelter 2 years, desperately needs a home
   📞 Contact: +91-80-2658-5858

NEXT STEPS:
1. Visit CUPA Second Chance Adoption Center
2. Hours: 10 AM - 5 PM (Tue-Sun)
3. Bring: Valid ID and address proof
4. They'll arrange a home visit to ensure good fit
5. Post-adoption support included

Both dogs would thrive with your lifestyle - Bruno if you want moderate activity, Max if you prefer minimal exercise!
```

**YOU SAY**:
> "The agent understood their constraints, matched temperament to lifestyle, and gave clear next steps. It even flagged an urgent case."

---

**Scenario 3: Finding Resources (30 seconds)**

**TYPE IN AGENT**:
```
I want to help. Which shelter needs support?
```

**AGENT RESPONDS**:
```
Both major shelters have urgent needs:

🏥 **CUPA** (Sarjapura Road)
Urgent needs:
- Dog food
- Foster homes for puppies
- Volunteers for weekend shifts
Contact: +91-80-2658-5858

🏥 **Charlie's Animal Rescue Centre** (Hennur)
Urgent needs:
- Monthly sponsors
- Medicines for senior animals
- Hay and fodder (they rescue farm animals too)
Contact: +91-80-2846-3982

You can also:
- Volunteer as a rescue coordinator
- Foster animals temporarily
- Donate supplies directly

Would you like me to connect you with volunteer coordinators in your area?
```

---

### Step 5.2: Create Presentation (5 slides max)

**Slide 1: The Problem**
- Title: "Finding Help at 2 AM Shouldn't Be This Hard"
- Images: Fragmented websites, WhatsApp groups, confusion
- Text: "Bengaluru's rescue ecosystem is fractured across 10+ organizations"

**Slide 2: Our Solution**
- Title: "Bengaluru Pet Rescue Assistant"
- Screenshot of agent in action
- "AI agent that coordinates emergencies, matches adoptions, connects resources"

**Slide 3: Architecture**
- Simple diagram:
  ```
  User → Elastic Agent Builder → Elasticsearch (geo+vector search)
                ↓
          AWS Bedrock (Claude) → Natural language responses
  ```
- Technologies: Elastic Agent Builder, Elasticsearch, Jina, Bedrock, geo-search

**Slide 4: Real Data, Real Impact**
- "Data Sources: CUPA, Charlie's, verified vet directories"
- "20+ records, Bangalore-specific, actionable"
- Show Kibana dashboard

**Slide 5: Live Demo**
- "Let's see it in action..."
- (Then do your 3 scenarios)

---

### Step 5.3: Backup Plan

**If live demo fails**:

1. **Have screenshots** of all 3 scenarios
2. **Have a video recording** (record your screen testing agent)
3. **Have the data in Kibana** - you can show searches directly

**Practice saying**:
> "While the agent interface is loading, let me show you the backend..." [switch to Kibana, run a geo-search query]

---

## Phase 6: Final Polish (20 minutes)

### Quick Wins for Extra Points

**1. Add Citations** (5 min)
In Agent Builder personality prompt, add:
```
ALWAYS cite your sources:
- Vet recommendations: Include clinic name
- Pet matches: Include shelter name
- Statistics: Mention where data came from
```

**2. Add Actionable Links** (5 min)
Format phone numbers as clickable:
```
📞 <a href="tel:+918041515555">Call: +91-80-4151-5555</a>
📍 <a href="https://maps.google.com/?q=12.9352,77.6245">Get Directions</a>
```

**3. Add Urgency Indicators** (5 min)
```
⚠️ URGENT: Long-term shelter resident
🆘 EMERGENCY: 24x7 service available
💚 PRIORITY: Senior dog needs home
```

**4. Test on Mobile** (5 min)
Open agent on your phone, verify it works

---

## Troubleshooting Guide

### Problem: Elasticsearch connection fails

**Solution**:
```bash
# Test with curl
curl -X GET "https://my-elasticsearch-project-d2fdd3.es.us-east-1.aws.elastic.cloud:443" \
  -H "Authorization: ApiKey YOUR_API_KEY"
```

Check:
- Is API key correct?
- Is endpoint URL correct (include :443)?

---

### Problem: No search results

**Solution**:
Check index has data:
```json
GET /bengaluru-pet-rescue/_count
```

If count is 0, data didn't load. Re-run upload script.

---

### Problem: Bedrock not working

**Solution**:
1. Check AWS credentials are correct
2. Verify region is `us-east-1`
3. Test Bedrock directly:

```python
import boto3

bedrock = boto3.client(
    service_name='bedrock-runtime',
    region_name='us-east-1',
    aws_access_key_id='YOUR_KEY',
    aws_secret_access_key='YOUR_SECRET'
)

response = bedrock.invoke_model(
    modelId='anthropic.claude-3-5-sonnet-20241022-v2:0',
    body='{"messages":[{"role":"user","content":"Hello"}],"max_tokens":100}'
)
```

---

### Problem: Agent gives wrong answers

**Solution**:
1. Check system prompt is clear
2. Verify Elasticsearch queries return correct data
3. Test queries directly in Kibana first
4. Adjust tool descriptions to be more specific

---

## Time Management Checklist

**With 3.5 hours left, prioritize like this**:

### MUST DO (2 hours):
- [ ] Index sample data (20 records minimum)
- [ ] Create basic agent with Elasticsearch connection
- [ ] Test emergency vet search
- [ ] Test adoption search
- [ ] Integrate Bedrock for responses
- [ ] Prepare 3-scenario demo script

### SHOULD DO (1 hour):
- [ ] Add semantic search
- [ ] Create Kibana dashboard
- [ ] Test on mobile
- [ ] Polish agent responses
- [ ] Add citations and links

### NICE TO HAVE (30 min):
- [ ] ES|QL analytics
- [ ] Video recording backup
- [ ] Extra data sources
- [ ] WhatsApp integration

---

## Final Checklist Before Presenting

- [ ] Agent responds to all 3 demo scenarios correctly
- [ ] Data is in Elasticsearch and searchable
- [ ] Bedrock integration working
- [ ] Phone numbers and addresses are correct
- [ ] Kibana dashboard created
- [ ] Presentation slides ready (5 max)
- [ ] Demo script practiced (under 5 minutes total)
- [ ] Backup screenshots saved
- [ ] Laptop charged
- [ ] Internet connection tested
- [ ] Sources cited in presentation

---

## Judging Criteria - Final Check

| Criteria | Points | How You'll Score |
|----------|--------|------------------|
| **Real-world impact** | 25 | Emergency scenario, Bangalore-specific data, actual CUPA/Charlie's info |
| **Data effort** | 15 | 20 records, multiple sources (vets, shelters, pets, rescuers), geocoded |
| **Elastic usage** | 20 | Agent Builder + Elasticsearch + geo-search + (semantic search) + (Kibana) |
| **AWS usage** | 20 | Bedrock (Claude) for natural language processing |
| **Actionability** | 10 | Phone numbers, directions, next steps in every response |
| **Demo quality** | 10 | Strong narrative, live demo, 3 scenarios showing different use cases |

**Target Score**: 85-95/100

**Winning Strategy**:
- Emergency scenario is your hook (hits impact hard)
- Multiple data sources (CUPA, Charlie's, vets, rescuers)
- Geo-search + semantic search shows Elastic depth
- Bedrock integration is solid AWS usage
- Every result is actionable
- Demo tells a story

---

## Quick Reference Commands

**Check data count**:
```json
GET /bengaluru-pet-rescue/_count
```

**Search all vets**:
```json
GET /bengaluru-pet-rescue/_search
{
  "query": { "term": { "type": "veterinary_clinic" } }
}
```

**Geo search (5km from Koramangala)**:
```json
GET /bengaluru-pet-rescue/_search
{
  "query": {
    "bool": {
      "must": { "term": { "type": "veterinary_clinic" } },
      "filter": {
        "geo_distance": {
          "distance": "5km",
          "location.geo_point": { "lat": 12.9352, "lon": 77.6245 }
        }
      }
    }
  }
}
```

**Find adoptable dogs**:
```json
GET /bengaluru-pet-rescue/_search
{
  "query": {
    "bool": {
      "must": [
        { "term": { "type": "adoptable_pet" } },
        { "term": { "animal_type": "dog" } }
      ]
    }
  }
}
```

---

## You've Got This! 🚀

**Remember**:
- Focus on the emergency scenario - it's your strongest demo
- Real Bangalore data beats quantity
- Actionable > informational
- Practice your narrative
- Have fun with it!

The judges want to see something that could actually help people and animals in Bengaluru. You're building exactly that.

**Good luck!** 🐕🐈💚

---

## Emergency Contact (During Hackathon)

If you get stuck:
1. Find mentors at the venue
2. Check Elastic documentation: https://elastic.co/docs
3. AWS Bedrock docs: https://docs.aws.amazon.com/bedrock/
4. Ask other participants (collaboration is encouraged!)

**Most important**: Don't get stuck on one problem for >20 minutes. Move on, come back later if time permits.
