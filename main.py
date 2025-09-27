import streamlit as st
import random

# --- Page setup ---
st.set_page_config(page_title="Customer Service Chatbot", page_icon="💬", layout="wide")
st.markdown("""
    <h1 style='text-align: center; color: #4B0082;'>Customer Service Chatbot</h1>
    <p style='text-align: center;'>Ask me anything about our services!</p>
""", unsafe_allow_html=True)

# --- Predefined responses ---
responses = {
    "greeting": ["Hello! How can I help you today?", "Hi there! How can I assist you?", "Hey! What can I do for you today?"],
    "hours": ["Our working hours are 9 AM to 6 PM, Monday to Friday.", "We are open from 9 to 6, weekdays."],
    "payment": ["We accept credit cards, debit cards, and PayPal.", "You can pay using Visa, Mastercard, or PayPal."],
    "shipping": ["Shipping usually takes 3-5 business days.", "Your order will arrive within 3-5 days."],
    "refund": ["You can request a refund within 30 days of purchase.", "Refunds are processed within 5-7 business days."],
    "default": ["I'm sorry, I didn't understand that. Can you please rephrase?", "Hmm, I'm not sure about that. Can you try asking differently?"]
}

# --- Simple keyword matching function ---
def get_response(user_input):
    user_input = user_input.lower()
    
    if any(word in user_input for word in ["hi", "hello", "hey"]):
        return random.choice(responses["greeting"])
    elif any(word in user_input for word in ["hour", "time", "open", "close"]):
        return random.choice(responses["hours"])
    elif any(word in user_input for word in ["pay", "payment", "credit", "card", "paypal"]):
        return random.choice(responses["payment"])
    elif any(word in user_input for word in ["ship", "delivery", "order"]):
        return random.choice(responses["shipping"])
    elif any(word in user_input for word in ["refund", "return", "money back"]):
        return random.choice(responses["refund"])
    else:
        return random.choice(responses["default"])

# --- Chatbot UI ---
st.subheader("Chat with our bot:")
user_input = st.text_input("Type your message here:")

if user_input:
    response = get_response(user_input)
    st.markdown(f"**Bot:** {response}")

# --- Optional: conversation history ---
if "history" not in st.session_state:
    st.session_state.history = []

if user_input:
    st.session_state.history.append(("You", user_input))
    st.session_state.history.append(("Bot", response))

for speaker, message in st.session_state.history:
    if speaker == "You":
        st.markdown(f"**{speaker}:** {message}")
    else:
        st.markdown(f"**{speaker}:** {message}")
