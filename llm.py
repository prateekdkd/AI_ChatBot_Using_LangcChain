import streamlit as st
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load API key
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path, override=True)

groq_api_key = os.getenv("GROQ_API_KEY")

# Initialize model
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    api_key=groq_api_key
)

# Streamlit page configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 AI Chatbot")
st.caption("Powered by LangChain and Groq")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Ask me anything...")


if user_input:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):
            response = llm.invoke(user_input)
            answer = response.content

        st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

st.markdown("""
<style>
.stApp {
    padding-bottom: 60px;
}

footer {
    visibility: hidden;
}

.stApp::after {
    content: "Build by @Prateek_Dhakar";
    position: fixed;
    bottom: 8px;
    left: 0;
    width: 100%;
    text-align: center;
    color: white;
    font-size: 13px;
    z-index: 999;
}
</style>
""", unsafe_allow_html=True)
