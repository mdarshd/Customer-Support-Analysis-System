# Customer Support Ticket Analysis

An AI-powered customer support triage tool. It takes an incoming customer
message and uses Google's Gemini API to classify it and draft a response —
returning a category, sentiment, urgency level, and a professional reply
draft in a single call.

## How It Works

1. A customer support message is submitted (locally via `app.py`, or in
   production via the AWS Lambda handler in `lambda_function.py`).
2. The message is sent to Gemini with a system instruction that enforces
   a strict output format.
3. The model returns a structured analysis:
   - **Category** — Billing / Technical / Shipping / General
   - **Sentiment** — Positive / Neutral / Negative
   - **Urgency** — Low / Medium / High
   - **Reply draft** — a professional response ready for an agent to review

If the primary model is unavailable, the analysis automatically retries
with a backup model.

## Tech Stack

- Python
- Google Gemini API (`google-genai`)
- AWS Lambda (production deployment target)

## Project Structure

```
customer-support-analysis/
├── app.py               Local test script — analyze a sample ticket
├── lambda_function.py   AWS Lambda handler for production use
├── requirements.txt     Python dependencies
├── .env.example          Example environment configuration
├── .gitignore
├── LICENSE
└── README.md
```

## Setup

1. Clone the repository:
   ```
   git clone https://github.com/<your-username>/customer-support-analysis.git
   cd customer-support-analysis
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Configure your Gemini API key. Copy `.env.example` to `.env` and set
   your own key, or export it directly:
   ```
   export GEMINI_API_KEY="your-gemini-api-key"
   ```

4. Run the local test script:
   ```
   python app.py
   ```

## Deploying to AWS Lambda

Package `lambda_function.py` with its dependencies and deploy it as a
Lambda function. Set `GEMINI_API_KEY` as a Lambda environment variable
(Lambda console → Configuration → Environment variables) rather than
hardcoding it in source.

The handler expects an event with a `customer_message` field:

```json
{ "customer_message": "My order hasn't arrived yet." }
```

and returns a JSON body containing the ticket ID and the AI analysis.

## Notes

- The Gemini API key is never hardcoded in source. It is read from the
  `GEMINI_API_KEY` environment variable at runtime.
- This version processes and returns each ticket's analysis directly in
  the response — no external database is required to run it.

## License

This project is licensed under the MIT License. See `LICENSE` for details.
