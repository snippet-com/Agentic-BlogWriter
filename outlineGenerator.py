import json

from google.genai import types

from config import client, MODEL_NAME


def generate_outline(topic: str) -> list:
    """Generate a 3-point blog outline."""

    prompt = f"""
    Create a 3-bullet point outline for a comprehensive blog post about '{topic}'.

    Each bullet point should be a compelling section title that covers a key aspect of the topic.

    Return ONLY a JSON list of strings.

    Example:
    ["Intro", "Applications", "Future"]
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
        ),
    )

    return json.loads(response.text)