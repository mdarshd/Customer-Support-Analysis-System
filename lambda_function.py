"""
AWS Lambda handler for Customer Support Ticket Analysis
------------------------------------------------------------
Receives a customer support message, analyzes it with the Gemini API,
and returns a structured result (category, sentiment, urgency, and a
draft reply) directly in the response body.

The Gemini API key is read from the GEMINI_API_KEY Lambda environment
variable and is never hardcoded in source.
"""

import json
import os
import uuid

from google import genai
from google.genai import types

SYSTEM_INSTRUCTION = """
You are an advanced Customer Support AI. Analyze the incoming customer ticket.
Provide the output STRICTLY in the following format:
CATEGORY: [Billing / Technical / Shipping / General]
SENTIMENT: [Positive / Neutral / Negative]
URGENCY: [Low / Medium / High]
REPLY_DRAFT: [Write a professional response]
"""

PRIMARY_MODEL = "gemini-2.5-flash"
BACKUP_MODEL = "gemini-2.5-8b"


def get_client() -> genai.Client:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable is not set.")
    return genai.Client(api_key=api_key)


def analyze_ticket(client: genai.Client, message: str) -> str:
    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION,
        temperature=0.3,
    )
    try:
        response = client.models.generate_content(
            model=PRIMARY_MODEL, contents=message, config=config
        )
        return response.text
    except Exception:
        response = client.models.generate_content(
            model=BACKUP_MODEL, contents=message, config=config
        )
        return response.text


def lambda_handler(event, context):
    """Entry point invoked by AWS Lambda for each incoming request."""
    print("Received event:", json.dumps(event))

    customer_msg = event.get("customer_message", "No message provided")
    ticket_id = str(uuid.uuid4())

    try:
        client = get_client()
        ai_result = analyze_ticket(client, customer_msg)
    except Exception as e:
        return {"statusCode": 500, "body": json.dumps({"error": str(e)})}

    return {
        "statusCode": 200,
        "body": json.dumps(
            {
                "message": "Ticket processed successfully!",
                "ticket_id": ticket_id,
                "ai_analysis": ai_result,
            }
        ),
    }
