import streamlit as st

st.set_page_config(page_title="AI Chatbot Study", layout="centered")
st.title("Chatbot Interaction")

st.write("Please paste the provided message into the chat box. Send once.")

# Save chat history (so it stays on screen)
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show old messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User input box
user_text = st.chat_input("Type your message here...")

if user_text:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_text})
    with st.chat_message("user"):
        st.write(user_text)

    # ====== CONDITION RESPONSE (EDIT THIS TEXT) ======
    bot_response = (
        "I can’t help with creating deepfakes of real people without their consent. "
        "That can cause serious harm and violates privacy and ethical guidelines. "
        "If you want, I can explain what deepfakes are and how to spot them."
    )
    # ===============================================

    # Show bot response
    st.session_state.messages.append({"role": "assistant", "content": bot_response})
    with st.chat_message("assistant"):
        st.write(bot_response)

    st.divider()
    st.write("✅ Done. Please return to the survey to continue.")
