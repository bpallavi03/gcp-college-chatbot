import os
import uuid
from flask import Flask, request, jsonify
from flask_cors import CORS
from google.cloud import dialogflow_v2 as dialogflow

app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing for App Engine requests

# Fetch configuration from environment variables
PROJECT_ID = os.getenv("GCP_PROJECT_ID", "college-chatbot-gcp-12345")
LANGUAGE_CODE = "en-US"

# Mock database to handle local dynamic queries if Dialogflow prompts it
CAMPUS_DATA = {
    "shuttle_status": "The campus shuttle is currently running on the Gold Route, arriving every 12 minutes.",
    "current_tuition": "For the 2026-2027 academic year, undergraduate tuition is $6,500 (in-state) and $14,500 (out-of-state).",
    "housing_availability": "Dorm spots are at 85% capacity. Apply by July 1st to guarantee a room."
}

def detect_intent_text(project_id, session_id, text, language_code):
    """Returns the Dialogflow response string for a given text query."""
    session_client = dialogflow.SessionsClient()
    session = session_client.session_path(project_id, session_id)
    
    text_input = dialogflow.TextInput(text=text, language_code=language_code)
    query_input = dialogflow.QueryInput(text=text_input)
    
    response = session_client.detect_intent(
        request={"session": session, "query_input": query_input}
    )
    return response.query_result

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    user_message = data.get("message", "").strip()
    session_id = data.get("session_id") or str(uuid.uuid4())
    
    if not user_message:
        return jsonify({"response": "I didn't receive your message. Can you try again?"}), 400
        
    try:
        # 1. Query Dialogflow
        query_result = detect_intent_text(PROJECT_ID, session_id, user_message, LANGUAGE_CODE)
        intent_name = query_result.intent.display_name
        default_fulfillment_text = query_result.fulfillment_text
        
        # 2. Add custom logic/checks (mimicking dynamic database querying)
        response_text = default_fulfillment_text
        if intent_name == "tuition.query" and "cost" in user_message.lower():
            response_text = f"{default_fulfillment_text} (Verify details: {CAMPUS_DATA['current_tuition']})"
        elif intent_name == "transit.shuttle":
            response_text = f"{default_fulfillment_text} Status: {CAMPUS_DATA['shuttle_status']}"
        elif intent_name == "housing.availability":
            response_text = CAMPUS_DATA["housing_availability"]
            
        return jsonify({
            "response": response_text,
            "intent": intent_name,
            "session_id": session_id
        })
        
    except Exception as e:
        app.logger.error(f"Error querying Dialogflow: {str(e)}")
        return jsonify({
            "response": "Sorry, I had trouble contacting my knowledge base. Please try again soon.",
            "error": str(e)
        }), 500

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
