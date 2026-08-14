# AI Email Generator - Fixed Backend

This backend exposes a Flask API that generates emails with Gemini.

## Files

- `app.py` - Flask API entry point. Run this locally.
- `email_generator.py` - Gemini API integration.
- `prompts.py` - Email prompt builder.
- `utils.py` - Subject/body parser.
- `requirements.txt` - Python dependencies.
- `.env.example` - Environment variable template.

## Local setup

1. Create a virtual environment.
2. Install dependencies:

   `pip install -r requirements.txt`

3. Create `.env` from `.env.example`.
4. Add your Gemini API key:

   `GEMINI_API_KEY=your_real_key`

5. Start the backend:

   `python app.py`

The API will run on:

`http://localhost:5000`

Health check:

`http://localhost:5000/api/health`

## Generate endpoint

POST:

`/api/generate`

JSON body:

{
  "emailType": "Leave Request",
  "recipient": "Manager",
  "tone": "Professional",
  "length": "Medium",
  "additionalDetails": "I need leave for two days next week."
}

Successful response:

{
  "success": true,
  "subject": "Leave Request",
  "body": "Dear Manager, ..."
}

## Render

Build command:

`pip install -r requirements.txt`

Start command:

`gunicorn app:app`

Set these Render environment variables:

- `GEMINI_API_KEY` = your Gemini API key
- `FRONTEND_URL` = your deployed frontend URL

Never commit your real Gemini API key to GitHub.
