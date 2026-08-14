def build_email_prompt(
    email_type: str,
    recipient: str,
    tone: str,
    length: str,
    additional_details: str
) -> str:
    return f"""
You are a professional email writer.

Create a clear, natural and ready-to-send email.

Requirements:
- Email type: {email_type or "General"}
- Recipient: {recipient or "Professional recipient"}
- Tone: {tone or "Professional"}
- Length: {length or "Medium"}
- Additional details: {additional_details}

Return the result in exactly this format:

SUBJECT: <short professional subject>

BODY:
<complete email body>

Do not add explanations, markdown code fences, or commentary outside this format.
""".strip()
