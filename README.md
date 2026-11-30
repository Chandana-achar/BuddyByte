# 🤖 ByteBuddy – Your Friendly AI Companion

[![Live Demo](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://chandana-achar-buddybyte-chatbot-lhdxkg.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30%2B-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-Flash--Lite-8E75B2?logo=google-gemini&logoColor=white)](https://ai.google.dev/)
[![LangChain](https://img.shields.io/badge/LangChain-Orchestration-1C3C3C?logo=langchain&logoColor=white)](https://www.langchain.com/)

> 🚀 **Live Demo:** Try ByteBuddy directly in your browser: [**chandana-achar-buddybyte-chatbot-lhdxkg.streamlit.app**](https://chandana-achar-buddybyte-chatbot-lhdxkg.streamlit.app/)

ByteBuddy is an intelligent, witty AI chatbot crafted with **Streamlit**, **LangChain**, and **Google Gemini**. Featuring a modern, custom dark-themed UI and persistent multi-turn conversational memory, ByteBuddy pairs conversational wit and humor with fast, helpful responses.

---

## 📑 Table of Contents

- [🌐 Live Demo](#-live-demo)
- [Overview](#-overview)
- [Project Preview](#-project-preview)
- [Key Features](#-key-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [How It Works](#-how-it-works)
- [Installation and Setup](#-installation-and-setup)
- [Environment Variables](#-environment-variables)
- [How to Run](#-how-to-run)
- [Usage Guide](#-usage-guide)
- [Future Improvements](#-future-improvements)
- [Contributing](#-contributing)
- [License](#-license)
- [Author](#-author)

---

## 🌐 Live Demo

You can try out ByteBuddy directly without any local installation:

👉 **[Launch ByteBuddy on Streamlit Cloud](https://chandana-achar-buddybyte-chatbot-lhdxkg.streamlit.app/)**

```text
https://chandana-achar-buddybyte-chatbot-lhdxkg.streamlit.app/
```

---

## 🌟 Overview

ByteBuddy brings conversational AI to life with personality. Unlike generic assistants, ByteBuddy is instructed with a fun, witty demeanor while remaining fast and informative. Built using Google's efficient **Gemini 3.5 Flash-Lite** model and orchestrated via **LangChain**, ByteBuddy maintains conversational context across prompts so you can have fluid, dynamic dialogs directly inside your browser.

---

## 📸 Project Preview

<!-- Add your UI screenshot here: Place your screenshot in an 'assets/' directory and link it below -->
![ByteBuddy Interface Preview](assets/preview.png)

> **Note to maintainer / visitor:** To display a preview, take a screenshot of ByteBuddy running locally, save it as `assets/preview.png`, and commit it to your repository.

---

## ✨ Key Features

| Feature | Description |
| :--- | :--- |
| **Humorous Personality** | Configured with a system persona to deliver entertaining, witty, and lighthearted answers. |
| **Sleek Custom Streamlit UI** | Styled with a polished dark glassmorphism aesthetic, custom avatars, tailored chat cards, and responsive input controls. |
| **Google Gemini Integration** | Powered by `gemini-3.5-flash-lite` via `langchain-google-genai` for high-speed, cost-effective inference. |
| **Multi-Turn Context History** | Seamlessly persists session state (`AIMessage`, `HumanMessage`, `SystemMessage`) across turns. |
| **Built-in Exit Command** | Type `exit` into the prompt anytime to gracefully end the conversation session. |
| **Secure Key Handling** | Utilizes `python-dotenv` to ensure your private API keys remain secure and excluded from source control. |

---

## 🛠️ Tech Stack

- **Language:** [Python](https://www.python.org/) (3.10+)
- **Frontend / Framework:** [Streamlit](https://streamlit.io/)
- **LLM Orchestration:** [LangChain](https://www.langchain.com/) (`langchain`, `langchain-google-genai`)
- **Foundation Model:** [Google Gemini 3.5 Flash-Lite](https://ai.google.dev/)
- **Configuration & Environment:** [python-dotenv](https://github.com/theskumar/python-dotenv)

---

## 📂 Project Structure

```text
Generative-AI/
├── .env.example        # Template for required environment variables
├── .gitignore          # Rules for ignoring virtual envs, secrets, and cache
├── chatbot.py          # Main Streamlit app containing UI and LangChain logic
├── README.md           # Project documentation and setup guide
└── requirements.txt    # Project dependencies
```

---

## 🔄 How It Works

```text
[User Prompt]
      │
      ▼
[Streamlit Interface] ──(Checks for "exit" command)
      │
      ▼
[Session State Memory] ──(Appends HumanMessage to context history)
      │
      ▼
[LangChain Google GenAI Model] ──(Invokes gemini-3.5-flash-lite with System + Chat History)
      │
      ▼
[AI Response Generation] ──(Parsed from response text / content blocks)
      │
      ▼
[UI Render & Context Update] ──(Appends AIMessage and updates interactive chat window)
```

1. **User Input:** The user types a message in the Streamlit chat input.
2. **Command Check:** If the input equals `exit`, the session halts gracefully.
3. **Context Assembly:** The new query is transformed into a `HumanMessage` and added alongside previous `SystemMessage`, `HumanMessage`, and `AIMessage` instances in `st.session_state`.
4. **Model Inference:** LangChain passes the entire context history to Gemini 3.5 Flash-Lite.
5. **Display & Record:** The generated response is rendered with a dedicated assistant avatar and appended to the conversational state.

---

## 🚀 Installation and Setup

Follow these steps to get ByteBuddy running locally:

### 1. Clone the Repository

```bash
git clone https://github.com/Chandana-achar/BuddyByte.git
cd BuddyByte
```

### 2. Create and Activate a Virtual Environment

- **On Windows (PowerShell):**
  ```powershell
  python -m venv .venv
  .venv\Scripts\Activate.ps1
  ```

- **On macOS / Linux:**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

ByteBuddy requires a Google Gemini API key to interact with Google's generative models.

1. Obtain an API key from [Google AI Studio](https://aistudio.google.com/).
2. Copy the template `.env.example` file to `.env`:
   ```bash
   cp .env.example .env
   ```
   *(On Windows Command Prompt: `copy .env.example .env`)*
3. Open `.env` in a text editor and provide your actual API key:
   ```env
   GOOGLE_API_KEY="AIzaSyYourActualAPIKeyHere"
   GEMINI_API_KEY="AIzaSyYourActualAPIKeyHere"
   ```

> ⚠️ **Important:** Never commit your `.env` file to GitHub. The `.gitignore` file is already configured to keep your credentials safe.

---

## 💻 How to Run

Launch the Streamlit application:

```bash
streamlit run chatbot.py
```

Streamlit will launch local and network URLs (typically `http://localhost:8501`). Open this URL in your web browser to start chatting with ByteBuddy.

---

## 💬 Usage Guide

- **Chatting:** Type any question, riddle, or joke in the message input at the bottom and hit Enter.
- **Context Awareness:** Ask follow-up questions; ByteBuddy remembers previous questions in the current session.
- **Ending Session:** Type `exit` into the prompt to stop the chat session.
- **Resetting:** Refresh your browser window at any time to clear the chat history and start fresh.

---

## 🔮 Future Improvements

- [ ] **Streaming Responses:** Add real-time token streaming (`st.write_stream`) for faster feedback.
- [ ] **Model Selector:** Allow users to switch between Gemini Flash, Pro, or Ultra models directly from a sidebar.
- [ ] **Adjustable Persona:** Provide controls in the sidebar to toggle between funny, sarcastic, technical, or formal personas.
- [ ] **Chat Export:** Export conversation history as a Markdown or JSON file.
- [ ] **Voice Input / Output:** Enable speech-to-text input and audio responses.

---

## 🤝 Contributing

Contributions are welcome! If you have suggestions or want to improve ByteBuddy:

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project currently has no specified license. All rights are reserved by the author. If you plan to use this code for commercial or open-source distribution, please contact the author or add an appropriate open-source license (such as MIT or Apache 2.0).

---

## 👤 Author

- **GitHub:** [@Chandana-achar](https://github.com/Chandana-achar)
- **Project:** ByteBuddy AI Companion
