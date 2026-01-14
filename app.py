import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
from utils import get_file_content

# --- Config ---
st.set_page_config(page_title="ElectroTech Support", page_icon="⚡", layout="centered")
load_dotenv()
FILES_DIR = os.path.join(os.getcwd(), "files")

# --- CSS Styling ---
st.markdown(
    """
<style>
    /* Main Background */
    .stApp {
        background-color: #0f172a; /* Dark Slate to match screenshot */
        color: #e2e8f0;
    }
    
    /* Hide Streamlit Header/Footer */
    header {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Header Card */
    .header-container {
        background-color: #1e293b;
        padding: 1.5rem;
        border-radius: 12px;
        margin-bottom: 2rem;
        border: 1px solid #334155;
        display: flex;
        align-items: center;
        gap: 1rem;
    }
    .icon-box {
        background-color: #f97316; /* Orange */
        width: 48px;
        height: 48px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 24px;
        color: white;
    }
    .title-text {
        font-size: 1.5rem;
        font-weight: 700;
        color: white;
        margin: 0;
    }
    .subtitle-text {
        font-size: 0.875rem;
        color: #94a3b8;
        margin: 0;
    }

    /* Chat Messages */
    .stChatMessage {
        background-color: transparent !important;
    }
    
    /* Assistant Bubble */
    div[data-testid="stChatMessage"] {
        background-color: #1e293b;
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 1rem;
        color: #e2e8f0;
    }
    /* User Bubble Override */
    div[data-testid="stChatMessage"]:nth-child(odd) {
         background-color: #f973161a; /* Slight orange tint */
         border: 1px solid #f9731640;
    }

    /* Input Field */
    .stTextInput input {
        background-color: #1e293b !important;
        color: white !important;
        border: 1px solid #334155 !important;
        border-radius: 8px !important;
    }
</style>
""",
    unsafe_allow_html=True,
)


# --- Logic ---
@st.cache_data(show_spinner=False)
def load_files_silently():
    """Scans and loads files without UI output."""
    if not os.path.exists(FILES_DIR):
        os.makedirs(FILES_DIR)

    texts, images = [], []
    for f in os.listdir(FILES_DIR):
        path = os.path.join(FILES_DIR, f)
        if os.path.isfile(path):
            t, c = get_file_content(path)
            if t == "text":
                texts.append(f"--- FILE: {f} ---\n{c}\n")
            elif t == "image" and c:
                images.append(c)
    return texts, images


def init_chat():
    if "chat" not in st.session_state:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            st.error("Missing API Key")
            st.stop()

        genai.configure(api_key=api_key)
        # Using 2.5 flash lite if available, else fallback to 1.5 flash
        try:
            model = genai.GenerativeModel("gemini-2.5-flash-lite")
        except:
            model = genai.GenerativeModel("gemini-1.5-flash")

        texts, images = load_files_silently()
        system = "You are a helpful assistant for ElectroTech Support. Answer questions based on the provided technical documents."

        history = [{"role": "user", "parts": [system, *texts, *images]}]
        history.append(
            {
                "role": "model",
                "parts": [
                    "Hello! I'm your ElectroTech assistant. How can I help you today?"
                ],
            }
        )

        st.session_state.chat = model.start_chat(history=history)
        st.session_state.msgs = [
            {
                "role": "assistant",
                "content": "Hello! I'm your ElectroTech assistant. How can I help you today?",
            }
        ]


# --- UI Header ---
st.markdown(
    """
<div class="header-container">
    <div class="icon-box">⚡</div>
    <div>
        <div class="title-text">ElectroTech Support</div>
        <div class="subtitle-text">Always ready to help</div>
    </div>
</div>
""",
    unsafe_allow_html=True,
)

init_chat()

# Display Messages
for m in st.session_state.msgs:
    with st.chat_message(m["role"]):
        st.write(m["content"])

# Input
if prompt := st.chat_input("Type your message..."):
    st.session_state.msgs.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    try:
        resp = st.session_state.chat.send_message(prompt)
        st.session_state.msgs.append({"role": "assistant", "content": resp.text})
        with st.chat_message("assistant"):
            st.write(resp.text)
    except Exception as e:
        st.error(f"Error: {e}")
