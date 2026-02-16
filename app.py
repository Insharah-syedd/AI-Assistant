import streamlit as st
import requests
import json

# --- Page Config ---
st.set_page_config(page_title="AI ASSITANT", layout="wide")

st.markdown("""
    <style>
    /* 1. Main Background */
    .stApp {
        background-color: #0d1117            
    }

    /* 2. Centering & Huge Fonts */
    .block-container {
        max-width: 1100px !important;
        margin: auto;
        padding-top: 60px !important;
    }

    /* Making all text BIG */
    .stMarkdown p, .stMarkdown li, div[data-testid="stMarkdownContainer"] > p {
        font-size: 30px !important; /* Extremely clear and large */
        line-height: 1.6 !important;
        color: #e6edf3 !important;
    }

    /* 3. Massive Chat Bubbles */
    [data-testid="stChatMessage"] {
        padding: 30px !important;
        margin-bottom: 30px !important;
        border-radius: 25px !important;
        border: 2px solid #30363d;
    }

    /* User Bubble */
    [data-testid="stChatMessageUser"] {
        background-color: #161b22 !important;
        border: 2px solid #58a6ff !important;
    }

    /* Assistant Bubble */
    [data-testid="stChatMessageAssistant"] {
        background-color: #0d1117 !important;
        border-left: 8px solid #58a6ff !important;
    }

    /* 4. MEGA INPUT BAR */
    .stChatInputContainer {
        padding: 40px 20px !important;
    }

    .stChatInputContainer textarea {
        font-size: 30px !important; /* Large text while typing */
        height: 100px !important;   /* Taller input box */
        padding: 30px !important;
        border-radius: 30px !important;
        background-color: #161b22 !important;
        border: 2px solid #58a6ff !important;
        color: white !important;
    }

    /* 5. Huge Titles */
    .mega-header {
        font-size: 80px !important;
        font-weight: 900;
        text-align: center;
        color: #58a6ff;
        margin-bottom: 0px;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        width: 350px !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.markdown("<h1 style='font-size: 50px;'>SETTING</h1>", unsafe_allow_html=True)
    st.divider()
    if st.button("🗑️ CLEAR CHAT", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

st.markdown('<h1 class="mega-header"> AI ASSISTANT </h1>', unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 30px; color: #8b949e;'>Desktop Performance Mode</p>", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --- Logic ---
if prompt := st.chat_input("Ask AI ASSISTANT a question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_res = ""
        try:
            r = requests.post("http://localhost:11434/api/generate", 
                              json={"model": "tinydolphin", "prompt": prompt, "stream": True}, 
                              stream=True)
            for line in r.iter_lines():
                if line:
                    chunk = json.loads(line)
                    full_res += chunk.get("response", "")
                    placeholder.markdown(f"<p style='font-size: 24px;'>{full_res} █</p>", unsafe_allow_html=True)
            
            placeholder.markdown(f"<p style='font-size: 30px;'>{full_res}</p>", unsafe_allow_html=True)
            st.session_state.messages.append({"role": "assistant", "content": full_res})
        except:
            st.error("Error: Check Ollama connection.")