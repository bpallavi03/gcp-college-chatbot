import os
import json
import zipfile
import uuid

# Define the 15 intents with training phrase and response
intents_data = [
    {
        "name": "admissions.apply",
        "phrase": "How do I apply to the college?",
        "response": "You can apply online through our Admissions portal at www.college.edu/apply. The application fee is $50."
    },
    {
        "name": "tuition.query",
        "phrase": "How much is tuition?",
        "response": "Undergraduate tuition is $6,500 per semester for in-state students and $14,500 per semester for out-of-state students."
    },
    {
        "name": "financial.aid",
        "phrase": "How do I apply for scholarships?",
        "response": "You can apply for scholarships and grants by completing the FAFSA at studentaid.gov using our school code 001234."
    },
    {
        "name": "housing.dorms",
        "phrase": "What are the housing options?",
        "response": "We offer traditional dorm rooms, suites, and campus apartments. Prices range from $3,200 to $5,100 per semester."
    },
    {
        "name": "courses.majors",
        "phrase": "What majors do you offer?",
        "response": "We offer over 50 undergraduate majors, including Computer Science, Business Administration, Nursing, and Psychology."
    },
    {
        "name": "academic.calendar",
        "phrase": "When do classes start?",
        "response": "Fall semester classes begin on August 24th, and Spring semester classes begin on January 11th."
    },
    {
        "name": "campus.life",
        "phrase": "Are there any student clubs?",
        "response": "Yes, we have over 120 student organizations, including academic clubs, cultural societies, and recreational groups."
    },
    {
        "name": "athletics.gym",
        "phrase": "What are the gym hours?",
        "response": "The student recreation center and gym are open Monday through Friday from 6:00 AM to 10:00 PM, and weekends from 8:00 AM to 8:00 PM."
    },
    {
        "name": "library.hours",
        "phrase": "When is the library open?",
        "response": "The main campus library is open 24/7 during midterm and final exam weeks, and from 7:00 AM to midnight on regular days."
    },
    {
        "name": "career.services",
        "phrase": "Can you help me find an internship?",
        "response": "Our Career Services office helps with resume reviews, mock interviews, and connecting you to internships via the Handshake portal."
    },
    {
        "name": "student.health",
        "phrase": "Where is the campus clinic?",
        "response": "The Student Health Center is located in Hall A and is open Monday through Friday from 8:00 AM to 5:00 PM for medical visits."
    },
    {
        "name": "international.students",
        "phrase": "How do I contact the international student office?",
        "response": "You can contact the International Student & Scholar Services team at international@college.edu for visa, I-20, and OPT assistance."
    },
    {
        "name": "it.support",
        "phrase": "How do I connect to the campus Wi-Fi?",
        "response": "Select the network 'Campus-Secure' on your device, log in using your student email username, and enter your portal password."
    },
    {
        "name": "parking.transit",
        "phrase": "How do I get a parking permit?",
        "response": "You can purchase a student semester parking permit online through the Parking Portal for $120."
    },
    {
        "name": "meal.plans",
        "phrase": "What meal plans are available?",
        "response": "We offer Unlimited, 14-meals-per-week, and 10-meals-per-week plans. All plans include $150 in Dining Dollars per semester."
    }
]

# Set up directory paths
workspace_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
temp_dir = os.path.join(workspace_dir, "scratch", "dialogflow_agent")
intents_dir = os.path.join(temp_dir, "intents")

os.makedirs(intents_dir, exist_ok=True)

# 1. Create agent.json
agent_json = {
  "description": "College Inquiry Chatbot Agent",
  "language": "en",
  "activeAssistantProviders": [],
  "disableInteractionLogs": False,
  "disableStackdriverLogs": False,
  "googleAssistant": {
    "googleAssistantCompatible": True,
    "welcomeIntentSignInRequired": False,
    "startIntents": [],
    "systemIntents": [],
    "endIntentIds": [],
    "oAuthLinking": {
      "required": False,
      "providerId": "",
      "authorizationUrl": "",
      "tokenUrl": "",
      "scopes": "",
      "privacyPolicyUrl": ""
    },
    "voiceType": "MALE_1",
    "capabilities": [],
    "env": "",
    "sdkVersion": "",
    "assistantApiVersion": "v1"
  },
  "defaultTimezone": "America/New_York",
  "webhook": {
    "url": "",
    "headers": {},
    "available": False,
    "useForDomains": false,
    "cloudFunctionsEnabled": false,
    "bypassLoadingDelay": false
  },
  "isPrivate": True,
  "mlMinConfidence": 0.3,
  "supportedLanguages": [],
  "onePlatformApiVersion": "v2",
  "analyzeQueryTextSentiment": False,
  "webhooks": [],
  "serviceAccountKey": ""
}

with open(os.path.join(temp_dir, "agent.json"), "w") as f:
    json.dump(agent_json, f, indent=2)

# 2. Create package.json
package_json = {
  "version": "1.0.0"
}

with open(os.path.join(temp_dir, "package.json"), "w") as f:
    json.dump(package_json, f, indent=2)

# 3. Create Intent files
for item in intents_data:
    intent_id = str(uuid.uuid4())
    intent_name = item["name"]
    phrase = item["phrase"]
    response = item["response"]

    # Intent structure
    intent_structure = {
      "id": intent_id,
      "name": intent_name,
      "auto": True,
      "contexts": [],
      "responses": [
        {
          "resetContexts": False,
          "affectedContexts": [],
          "parameters": [],
          "messages": [
            {
              "type": 0,
              "lang": "en",
              "condition": "",
              "speech": response
            }
          ],
          "defaultResponsePlatforms": {},
          "speech": []
        }
      ],
      "priority": 500000,
      "webhookUsed": False,
      "webhookForSlotFilling": False,
      "fallbackIntent": False,
      "events": [],
      "conditionalResponses": [],
      "condition": "",
      "conditionalFollowupEvents": []
    }

    # Intent user says structure
    usersays_structure = [
      {
        "id": str(uuid.uuid4()),
        "data": [
          {
            "text": phrase,
            "userDefined": False
          }
        ],
        "isTemplate": False,
        "count": 0,
        "updated": 0
      }
    ]

    # Write intent files
    with open(os.path.join(intents_dir, f"{intent_name}.json"), "w") as f:
        json.dump(intent_structure, f, indent=2)
        
    with open(os.path.join(intents_dir, f"{intent_name}_usersays_en.json"), "w") as f:
        json.dump(usersays_structure, f, indent=2)

# 4. Zip the files
zip_file_path = os.path.join(workspace_dir, "college_chatbot_dialogflow_agent.zip")
with zipfile.ZipFile(zip_file_path, "w", zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, files in os.walk(temp_dir):
        for file in files:
            file_path = os.path.join(root, file)
            # Maintain relative path inside zip
            arcname = os.path.relpath(file_path, temp_dir)
            zipf.write(file_path, arcname)

print(f"Successfully generated Dialogflow zip at: {zip_file_path}")
