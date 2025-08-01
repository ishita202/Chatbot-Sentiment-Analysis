import streamlit as st
from chatbot import get_response  

# Custom CSS for dark mode and chat styling
def add_custom_css():
    st.markdown(
        """
        <style>
        body {
            background-color: #121212;
            color: #e0e0e0;
        }
        .user-msg {
            text-align: right;
            background-color: #1f7a8c;
            color: white;
            padding: 10px 15px;
            border-radius: 15px;
            margin: 10px 0;
            display: inline-block;
            max-width: 75%;
        }
        .ai-msg {
            text-align: left;
            background-color: #333333;
            color: white;
            padding: 10px 15px;
            border-radius: 15px;
            margin: 10px 0;
            display: inline-block;
            max-width: 75%;
        }
        .sentiment-box {
            background-color: #444;
            color: white;
            padding: 10px;
            border-radius: 8px;
            margin-bottom: 10px;
            font-weight: bold;
            display: inline-block;
        }
        .stTextInput > div > div > input {
            background-color: #333333;
            color: white;
            border: 1px solid #555555;
        }
        .stButton > button {
            background-color: #1f7a8c;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 8px;
            font-size: 16px;
        }
        .stButton > button:hover {
            background-color: #144d5e;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

# Streamlit App
def main():
    st.set_page_config(page_title="Chatbot with Sentiment Analysis", layout="wide")
    add_custom_css()

    st.title("🤖 Chatbot with Sentiment Analysis")
    st.write("Ask me anything, and I'll analyze your sentiment while responding to your queries!")

    # Initialize conversation context
    if "context" not in st.session_state:
        st.session_state["context"] = ""
    if "messages" not in st.session_state:
        st.session_state["messages"] = []

    # Display previous messages
    for msg in st.session_state["messages"]:
        if msg["role"] == "user":
            st.markdown(f"<div class='user-msg'>{msg['text']}</div>", unsafe_allow_html=True)
        elif msg["role"] == "sentiment":
            st.markdown(f"<div class='sentiment-box'>Sentiment: {msg['text']}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='ai-msg'>{msg['text']}</div>", unsafe_allow_html=True)

    # User input form
    st.write("### Your Message")
    with st.form("user_input_form", clear_on_submit=True):
        user_input = st.text_input("Type your message here:", key="user_input")
        submitted = st.form_submit_button("Send")

    if submitted and user_input.strip():
        # Get response, sentiment, and updated context
        response, sentiment, updated_context = get_response(st.session_state["context"], user_input)

        # Update conversation history
        st.session_state["context"] = updated_context
        st.session_state["messages"].append({"role": "user", "text": user_input})
        st.session_state["messages"].append({"role": "sentiment", "text": sentiment})  # Show sentiment separately
        st.session_state["messages"].append({"role": "ai", "text": response})

if __name__ == "__main__":
    main()
