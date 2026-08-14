from flask import Flask, request, jsonify
from flask_cors import CORS
from prompts import build_email_prompt
from email_generator import generate_email_content
from utils import parse_generated_email
import os

app = Flask(__name__)

# Allow the deployed frontend to call this API.
# Set FRONTEND_URL on Render for tighter CORS control.
frontend_url = os.getenv("FRONTEND_URL", "").strip()

if frontend_url:
    allowed_origins = [x.strip() for x in frontend_url.split(",") if x.strip()]
else:
    # Convenient default for development/testing.
    allowed_origins = "*"

CORS(app, resources={r"/api/*": {"origins": allowed_origins}})


@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "service": "AI Email Generator API",
        "status": "ok"
    })


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "message": "API is working"
    })


@app.route("/api/generate", methods=["POST"])
def generate():
    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "success": False,
                "error": "Invalid or missing JSON request body."
            }), 400

        email_type = str(data.get("emailType", "")).strip()
        recipient = str(data.get("recipient", "")).strip()
        tone = str(data.get("tone", "")).strip()
        length = str(data.get("length", "")).strip()
        additional_details = str(data.get("additionalDetails", "")).strip()

        if not additional_details:
            return jsonify({
                "success": False,
                "error": "Please provide some additional details."
            }), 400

        prompt = build_email_prompt(
            email_type,
            recipient,
            tone,
            length,
            additional_details
        )

        raw_response = generate_email_content(prompt)

        subject, body = parse_generated_email(raw_response)

        if not body.strip():
            return jsonify({
                "success": False,
                "error": "Gemini returned an empty email."
            }), 500

        return jsonify({
            "success": True,
            "subject": subject,
            "body": body
        }), 200

    except Exception as exc:
        print(f"Generation error: {exc}")
        return jsonify({
            "success": False,
            "error": str(exc)
        }), 500


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)
