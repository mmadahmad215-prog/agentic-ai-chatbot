# chatbot_ui.py
import streamlit as st
import requests

st.title("🤖 Agentic AI Customer Support Bot")

customer_id = st.number_input("Enter your Customer ID:", min_value=1, value=101)
user_message = st.text_input("Type your message:")

if st.button("Send"):
    if user_message:
        try:
            response = requests.post(
                "http://127.0.0.1:8000/chat",
                json={"customer_id": customer_id, "text": user_message}
            )
            if response.status_code == 200:
                data = response.json()
                st.write(f"**Sentiment Detected:** {data['sentiment'].upper()}")
                st.write(f"**Bot Response:** {data['response']}")
            else:
                st.error(f"Error: {response.status_code}")
        except Exception as e:
            st.error(f"Server error: {e}")