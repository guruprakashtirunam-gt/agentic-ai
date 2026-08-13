from flask import Flask, request, jsonify
from flask_cors import CORS
from prompts import build_email_prompt
from email_generator import generate_email_content
from utils import parse_generated_email
import os

app = Flask(__name__)

# --------------------------------------------------------------------------
# CORS configuration
#
# The frontend is now deployed as a separate Render Static Site, so the
# backend must explicitly allow that origin to call the API. Set
# FRONTEND_URL in the backend's environment to the deployed frontend URL
# (e.g. https://your-frontend.onrender.com). Multiple origins can be
# supplied as a comma-separated list.
#
# For local development, http://localhost and http://127.0.0.1 origins on
# any port are allowed automatically.
# --------------------------------------------------------------------------
_frontend_url_env = os.getenv("FRONTEND_URL", "")
_allowed_origins = [o.strip() for o in _frontend_url_env.split(",") if o.strip()]

_local_dev_origins = [
    r"http://localhost:\d+",
    r"http://127\.0\.0\.1:\d+",
]

CORS(
    app,
    resources={r"/api/*": {"origins": _allowed_origins + _local_dev_origins}},
)


@app.route('/')
def index():
    # This service is API-only now that the frontend has been separated
    # into its own project. Kept as a simple health/info endpoint so
    # visiting the backend URL directly doesn't 404.
    return jsonify({
        "service": "AI Email Generator API",
        "status": "ok"
    })


@app.route('/api/health')
def health():
    return jsonify({"status": "ok"})


@app.route('/api/generate', methods=['POST'])
def generate():
    data = request.get_json(silent=True)

    if data is None:
        return jsonify({"error": "Invalid or missing JSON request body."}), 400

    email_type = data.get('emailType', '')
    recipient = data.get('recipient', '')
    tone = data.get('tone', '')
    length = data.get('length', '')
    additional_details = data.get('additionalDetails', '')

    if not additional_details.strip():
        return jsonify({"error": "Please provide some additional details."}), 400

    prompt = build_email_prompt(email_type, recipient, tone, length, additional_details)
    raw_response = generate_email_content(prompt)

    if raw_response.startswith("Error:") or raw_response.startswith("An error occurred"):
        return jsonify({"error": raw_response}), 500

    subject, body = parse_generated_email(raw_response)

    return jsonify({
        "subject": subject,
        "body": body
    })


if __name__ == '__main__':
    port = int(os.getenv("PORT", 5000))
    app.run(debug=True, port=port)
