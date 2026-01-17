# ai_agent.py
from textblob import TextBlob
import sqlite3

def analyze_sentiment(text):
    """
    Analyze the sentiment of the text.
    Returns: 'angry', 'neutral', or 'happy'
    """
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity < -0.2:
        return "angry"
    elif polarity > 0.2:
        return "happy"
    else:
        return "neutral"

def check_order(customer_id):
    """
    Look up order information from the CRM database.
    """
    conn = sqlite3.connect("crm.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM orders WHERE customer_id=?", (customer_id,))
    order = cursor.fetchone()
    conn.close()
    return order

def take_action(customer_id, sentiment):
    """
    Decide what action to take based on sentiment and order info.
    """
    order = check_order(customer_id)
    if not order:
        return "No order found."

    order_id, status = order[1], order[2]

    if sentiment == "angry" and status == "Delayed":
        return f"⚠️ I see your order {order_id} is delayed. I have escalated this to priority."

    if status == "Delivered":
        return f"✅ Your order {order_id} was delivered."

    return "I am reviewing your case"

# Test functions directly
if __name__ == "__main__":
    print("analyze_sentiment exists:", callable(analyze_sentiment))
    print("take_action exists:", callable(take_action))