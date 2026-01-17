# 🤖 Agentic AI Customer Support Bot

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.26-red?logo=streamlit)](https://streamlit.io/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.101-green?logo=fastapi)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## Overview
This project is an **AI-powered customer support chatbot** designed to handle real-time customer queries by integrating with a CRM database. Unlike traditional chatbots that provide generic responses, this **agentic AI bot** can:

- Analyze customer sentiment (positive, negative, neutral)
- Check the status of real orders in a CRM database
- Generate **dynamic responses** tailored to each customer
- Record feedback for continuous improvement

The bot is built using **Python, FastAPI, and Streamlit**, providing a fully interactive chat interface that mimics a real customer support agent.

---

## Features

1. **CRM Integration**
   - Fetches order status from a database.
   - Supports multiple customers with unique IDs.
   - Logs customer messages and feedback.

2. **Sentiment Analysis**
   - Detects customer sentiment (positive, negative, neutral).
   - Adjusts responses dynamically.

3. **Interactive Chat Interface**
   - Smooth web UI with Streamlit.
   - Displays sentiment next to bot responses.
   - Includes feedback buttons for each message.

4. **Agentic Responses**
   - Generates dynamic responses based on CRM data.
   - Provides actionable support, e.g., informing customers about delayed orders.

---

## Benefits of Adding This Chatbot

- **24/7 Customer Support**: Instant responses reduce wait time.
- **Reduced Workload**: Handles repetitive queries automatically.
- **Improved Customer Satisfaction**: Personalized and accurate responses build trust.
- **Data-Driven Insights**: Stores feedback and conversation history for analysis.
- **Scalable**: Can support multiple customers and grow with your business.

---

## Demo

![Chatbot Demo](https://via.placeholder.com/800x400.png?text=Your+Chatbot+Demo+GIF)

> Replace the placeholder above with a GIF or screenshot of your bot in action.

---

## How It Works

1. **Frontend (Streamlit UI)**
   - Users type messages and select a customer ID.
   - The bot displays messages in a chat-style interface with sentiment and feedback options.

2. **Backend (FastAPI API)**
   - Receives messages from the frontend.
   - Calls `ai_agent.py` functions to detect sentiment and generate responses.

3. **AI Agent (`ai_agent.py`)**
   - Queries the CRM database for order status.
   - Generates dynamic responses based on customer sentiment and order details.
   - Records customer messages and feedback.

---

## Tech Stack

- **Python** – core programming language
- **FastAPI** – backend API server
- **Streamlit** – frontend chat interface
- **SQLite** – CRM database for orders and feedback

---

## Getting Started


1. **Clone the repository:**

```bash
git clone https://github.com/your-username/agentic-ai-chatbot.git
cd agentic-ai-chatbot
```

2. **Install dependencies:**
```bash
python -m pip install fastapi uvicorn streamlit requests pydantic
```

3. **Setup CRM database:**
```bash
python crm_setup.py
```

4. **Start the backend:**
```bash
python -m uvicorn backend:app --reload
```

5. **Start the frontend:**
```bash
python -m streamlit run chatbot_ui.py
```

6. **Interact with the bot**
```bash
Select Customer ID

Type messages

See bot responses and provide feedback
