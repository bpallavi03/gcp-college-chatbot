import os
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Fetch the external IP of the GCE VM from environment variables (configured in app.yaml)
BACKEND_URL = os.getenv("BACKEND_API_URL", "http://localhost:5000/api/chat")

@app.route("/")
def index():
    # Tell the browser JS to call our own GAE endpoint '/api/chat' instead of GCE directly.
    # This solves HTTPS "Mixed Content" block and CORS issues 100% cleanly!
    return render_template("index.html", backend_url="/api/chat")

@app.route("/api/chat", methods=["POST"])
def proxy_chat():
    # Forward the request from App Engine (server-side) to the Compute Engine VM
    try:
        data = request.get_json()
        response = requests.post(BACKEND_URL, json=data, timeout=10)
        return jsonify(response.json()), response.status_code
    except Exception as e:
        app.logger.error(f"Proxy error connecting to GCE backend: {str(e)}")
        return jsonify({
            "response": "Unable to connect to the assistant backend server. Please verify the backend service is running.",
            "error": str(e)
        }), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
