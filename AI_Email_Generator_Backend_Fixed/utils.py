def parse_generated_email(text: str):
    """Extract subject and body, with a safe fallback if formatting differs."""
    text = (text or "").strip()

    if not text:
        return "Generated Email", ""

    subject = "Generated Email"
    body = text

    lines = text.splitlines()

    # Find SUBJECT:
    for i, line in enumerate(lines):
        if line.strip().lower().startswith("subject:"):
            subject = line.split(":", 1)[1].strip() or subject

            # BODY: can start on the same or a later line.
            body_start = None
            for j in range(i + 1, len(lines)):
                if lines[j].strip().lower() == "body:":
                    body_start = j + 1
                    break

            if body_start is not None:
                body = "\n".join(lines[body_start:]).strip()
            else:
                body = "\n".join(lines[i + 1:]).strip()

            break

    # Remove accidental BODY: prefix if the model returned it without SUBJECT.
    if body.lower().startswith("body:"):
        body = body.split(":", 1)[1].strip()

    if not body:
        body = text

    return subject, body
