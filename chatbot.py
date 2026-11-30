import os
import streamlit as st
from dotenv import load_dotenv
from langchain.messages import AIMessage, HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Retrieve API key from environment (.env) or Streamlit Cloud secrets
api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
if not api_key and hasattr(st, "secrets"):
    api_key = st.secrets.get("GOOGLE_API_KEY") or st.secrets.get("GEMINI_API_KEY")

st.set_page_config(
    page_title="ByteBuddy",
    page_icon="🤖",
    layout="centered"
)

if not api_key:
    st.error(
        "🔑 **Google Gemini API Key is missing!**\n\n"
        "- **Locally:** Add `GOOGLE_API_KEY=your_key` or `GEMINI_API_KEY=your_key` to your `.env` file.\n"
        "- **Streamlit Cloud:** Go to **Manage app** > **Settings** > **Secrets** and add:\n"
        "  ```toml\n"
        "  GOOGLE_API_KEY = \"your_gemini_api_key_here\"\n"
        "  ```"
    )
    st.stop()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    google_api_key=api_key
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    * {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: #10121a;
        color: #f1f5f9;
    }

    .block-container {
        max-width: 850px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    /* Main header */

    .main-header {
        background: linear-gradient(135deg, #242b49, #171c32);
        border: 1px solid #343d60;
        border-radius: 20px;
        padding: 25px 28px;
        margin-bottom: 25px;
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.2);
    }

    .bot-title {
        font-size: 32px;
        font-weight: 800;
        color: #ffffff;
        margin: 0;
        letter-spacing: -1px;
    }

    .bot-subtitle {
        font-size: 14px;
        color: #a5b4fc;
        margin-top: 8px;
    }

    .bot-status {
        display: inline-block;
        background: #1e3a35;
        color: #86efac;
        padding: 5px 12px;
        border-radius: 20px;
        font-size: 12px;
        margin-top: 15px;
    }

    /* Chat messages */

    [data-testid="stChatMessage"] {
        background: #1b2030;
        border: 1px solid #2b3248;
        border-radius: 16px;
        padding: 18px;
        margin-bottom: 15px;
    }

    [data-testid="stChatMessage"]:has(
        [data-testid="chatAvatarIcon-user"]
    ) {
        background: #242a40;
        border-color: #3b4260;
    }

    [data-testid="stChatMessage"] p {
        color: #e2e8f0;
        font-size: 15px;
        line-height: 1.8;
    }

    /* Chat input */

    [data-testid="stChatInput"] {
        background: #1b2030;
        border: 1px solid #3b4260;
        border-radius: 16px;
        padding: 5px;
    }

    [data-testid="stChatInput"]:focus-within {
        border-color: #818cf8;
        box-shadow: 0 0 0 2px rgba(129, 140, 248, 0.15);
    }

    [data-testid="stChatInput"] textarea {
        color: #ffffff;
        font-size: 15px;
    }

    [data-testid="stChatInput"] textarea::placeholder {
        color: #94a3b8;
    }

    [data-testid="stChatInput"] button {
        background: #6366f1;
        border-radius: 10px;
    }

    [data-testid="stChatInput"] button:hover {
        background: #818cf8;
    }

    /* Scrollbar */

    ::-webkit-scrollbar {
        width: 6px;
    }

    ::-webkit-scrollbar-thumb {
        background: #3b4260;
        border-radius: 10px;
    }

    /* Footer */

    .footer {
        text-align: center;
        color: #64748b;
        font-size: 12px;
        margin-top: 25px;
    }
</style>
""", unsafe_allow_html=True)


# Header

st.markdown("""
<div class="main-header">
    <div class="bot-title">🤖 ByteBuddy</div>
    <div class="bot-subtitle">
        Your friendly AI companion
    </div>
    <div class="bot-status">
        ● Ready to chat
    </div>
</div>
""", unsafe_allow_html=True)


# Chat history

if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(
            content="You are a funny assistant."
        )
    ]

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# Display previous messages

for message in st.session_state.chat_history:
    with st.chat_message(
        message["role"],
        avatar="🤖" if message["role"] == "assistant" else "🧑"
    ):
        st.markdown(message["content"])


# User input

prompt = st.chat_input("Message ByteBuddy...")


if prompt:

    if prompt.lower() == "exit":
        st.write("Exiting the chatbot. Goodbye!")
        st.stop()

    # Save user message

    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    st.session_state.chat_history.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user", avatar="🧑"):
        st.markdown(prompt)

    # Generate assistant response

    with st.chat_message("assistant", avatar="🤖"):

        with st.spinner("ByteBuddy is thinking..."):

            response = model.invoke(
                st.session_state.messages
            )

        if isinstance(response.content, str):
            response_text = response.content

        else:
            response_text = "".join(
                block.get("text", "")
                for block in response.content
                if isinstance(block, dict)
                and block.get("type") == "text"
            )

        st.markdown(response_text)

    # Save assistant response

    st.session_state.messages.append(
        AIMessage(content=response_text)
    )

    st.session_state.chat_history.append(
        {
            "role": "assistant",
            "content": response_text
        }
    )


# Footer

st.markdown("""
<div class="footer">
    ByteBuddy · Powered by Gemini
</div>
""", unsafe_allow_html=True)