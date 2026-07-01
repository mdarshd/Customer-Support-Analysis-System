"""
Customer Support Ticket Analyzer
------------------------------------
Uses Google's Gemini API to analyze an incoming customer support ticket
and produce a structured response: category, sentiment, urgency, and a
draft reply.

This script is a local test harness for the same logic deployed in
lambda_function.py. It calls the Gemini API directly and prints the
result — no external database is required to run or test the analysis.

The Gemini API key is read from the GEMINI_API_KEY environment variable
and is never hardcoded in source.
"""

import os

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
        raise RuntimeError(
            "GEMINI_API_KEY is not set. Export it or add it to a .env file."
        )
    return genai.Client(api_key=api_key)


def analyze_customer_ticket(client: genai.Client, ticket_text: str) -> str:
    """Analyze a ticket with the primary model, falling back on failure."""
    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION,
        temperature=0.3,
    )

    try:
        response = client.models.generate_content(
            model=PRIMARY_MODEL, contents=ticket_text, config=config
        )
        return response.text
    except Exception as primary_error:
        print(f"Primary model failed ({primary_error}); trying backup model.")
        try:
            response = client.models.generate_content(
                model=BACKUP_MODEL, contents=ticket_text, config=config
            )
            return response.text
        except Exception as backup_error:
            return f"CRITICAL: Both models failed. Backup error: {backup_error}"


def main() -> None:
    client = get_client()
    customer_msg = (
        "My order #12344 has not arrived yet. It's been two weeks! Where is it?"
    )

    result = analyze_customer_ticket(client, customer_msg)
    print("--- Analysis Result ---")
    print(result)


if __name__ == "__main__":
    main()
