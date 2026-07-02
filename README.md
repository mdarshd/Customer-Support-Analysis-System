<div align="center">

# 🎫 Customer Support Ticket Analysis System

### AI-Powered Customer Support Triage and Intelligent Response Generation using Google Gemini

<p align="center">

An intelligent customer support automation system that leverages <strong>Google Gemini</strong> to analyze incoming customer requests, classify support tickets, evaluate sentiment and urgency, and generate professional response drafts for customer service teams.

</p>

<p align="center">

<img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white">

<img src="https://img.shields.io/badge/Google-Gemini%20API-4285F4?style=for-the-badge&logo=google">

<img src="https://img.shields.io/badge/AWS-Lambda-FF9900?style=for-the-badge&logo=amazonaws">

<img src="https://img.shields.io/badge/Serverless-Architecture-success?style=for-the-badge">

<img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge">

</p>

</div>

---

# 📖 Overview

Modern customer support teams receive thousands of support requests every day, making manual ticket classification and prioritization both time-consuming and inconsistent. Delayed responses and incorrect prioritization can negatively impact customer satisfaction and operational efficiency.

This project presents an **AI-powered Customer Support Ticket Analysis System** that automates the initial support workflow using **Google Gemini**. The application intelligently analyzes customer messages, categorizes support requests, determines sentiment and urgency, and generates professional response drafts—all within a single inference pipeline.

Designed with a **serverless architecture**, the solution can be executed locally for development or deployed as an **AWS Lambda** function for scalable production use.

---

# 🎯 Objectives

- Automate customer support ticket classification.
- Identify customer sentiment and emotional tone.
- Determine ticket urgency for intelligent prioritization.
- Generate professional AI-assisted reply drafts.
- Demonstrate production-ready Generative AI integration.

---

# ✨ Key Features

## 🎯 Intelligent Ticket Classification

Automatically categorizes customer requests into predefined support domains, enabling faster ticket routing.

Supported categories include:

- Billing Issues
- Technical Support
- Shipping & Delivery
- General Inquiry

---

## 😊 Sentiment Analysis

Evaluates customer emotion to assist support teams in understanding customer expectations.

Supported sentiments:

- Positive
- Neutral
- Negative

---

## 🚨 Urgency Detection

Predicts the urgency level of incoming requests, helping customer support teams prioritize high-impact issues.

Priority Levels:

- Low
- Medium
- High

---

## 🤖 AI Response Generation

Utilizes **Google Gemini** to generate professional, context-aware response drafts that customer support agents can review before sending.

Generated responses are:

- Professional
- Context-aware
- Customer-friendly
- Ready for human review

---

## 🔄 Automatic Model Failover

To improve system reliability, the application automatically retries analysis using a backup Gemini model if the primary model is unavailable.

---

## ☁️ Serverless Deployment

The solution supports both:

- Local Python execution
- AWS Lambda deployment for scalable cloud-based inference

---

# 🏗 System Workflow

```text
Customer Support Message
            │
            ▼
     Google Gemini API
            │
            ▼
──────────────────────────────────
│ Ticket Classification          │
│ Sentiment Detection            │
│ Urgency Assessment             │
│ AI Reply Generation            │
──────────────────────────────────
            │
            ▼
 Structured JSON Response
            │
            ▼
 Customer Support Agent
```

---

# ⚙ Technology Stack

| Category | Technologies |
|------------|-------------|
| Programming Language | Python |
| Generative AI | Google Gemini API |
| AI SDK | google-genai |
| Cloud Platform | AWS Lambda |
| Environment Management | python-dotenv |
| Version Control | Git & GitHub |

---

# 📂 Repository Structure

```text
customer-support-analysis/
│
├── app.py                  # Local testing application
├── lambda_function.py      # AWS Lambda entry point
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/customer-support-analysis.git
```

Navigate into the project

```bash
cd customer-support-analysis
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

Install project dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Environment Configuration

Create a local environment file

```bash
cp .env.example .env
```

Configure your Gemini API key

```env
GEMINI_API_KEY=YOUR_API_KEY
```

API credentials are securely loaded using environment variables and are intentionally excluded from version control.

---

# ▶ Running the Application

Execute the local application

```bash
python app.py
```

---

# ☁️ AWS Lambda Deployment

Package the application along with its dependencies and deploy it as an AWS Lambda function.

Configure the following environment variable within the Lambda console:

```text
GEMINI_API_KEY=YOUR_API_KEY
```

Expected request payload

```json
{
  "customer_message": "My payment failed even though my card was charged."
}
```

Example response

```json
{
  "ticket_id": "TKT-1024",
  "category": "Billing",
  "sentiment": "Negative",
  "urgency": "High",
  "reply_draft": "We sincerely apologize for the inconvenience. Our billing team is currently reviewing your payment issue..."
}
```

---

# 📊 AI Capabilities

| AI Component | Purpose |
|--------------|---------|
| Google Gemini | Ticket Classification |
| Google Gemini | Sentiment Analysis |
| Google Gemini | Urgency Detection |
| Google Gemini | Response Generation |

---

# 💼 Engineering Skills Demonstrated

This project showcases practical software engineering and Generative AI development through:

- Prompt Engineering
- Large Language Model Integration
- AI-Powered Text Classification
- Sentiment Analysis
- Intelligent Response Generation
- Serverless Computing
- AWS Lambda Deployment
- REST-Oriented Event Processing
- Secure API Key Management
- Modular Python Development
- Production-Oriented AI Workflow Design

---

# 📈 Future Enhancements

- Multi-language ticket analysis
- CRM integration (Salesforce, Zendesk, Freshdesk)
- Human-in-the-loop approval workflow
- Email automation
- Ticket summarization
- Priority score prediction
- Dashboard analytics
- Amazon API Gateway integration
- Docker deployment
- CI/CD pipeline

---

# ⚠ Disclaimer

This project is intended for educational, research, and demonstration purposes.

Generated responses should be reviewed by customer support professionals before being sent to end users.

---

# 👨‍💻 Author

## Md Arshad

**Artificial Intelligence & Machine Learning Enthusiast**

### Areas of Interest

- Artificial Intelligence
- Generative AI
- Large Language Models
- Prompt Engineering
- Machine Learning
- Cloud Computing
- Python Development
- AI Automation

---

<div align="center">

### ⭐ If you found this project useful, consider giving it a Star.

</div>
