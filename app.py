import streamlit as st
import base64
import os
from rule_engine import detect_algorithm

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(
    page_title="Algomentor AI",
    page_icon="🤖",
    layout="wide"
)

# ---------------- BACKGROUND LOGIC ---------------- #
def get_base64_image(file_path):
    if os.path.exists(file_path):
        with open(file_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    return None

bg_base64 = get_base64_image("background.png")

if bg_base64:
    bg_css = f"""
    .stApp {{
        background-image: url("data:image/png;base64,{bg_base64}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    [data-testid="stSidebar"] {{
        background-color: rgba(253, 251, 247, 0.85) !important; /* Gentle transparent overlay */
        border-right: 1px solid rgba(0,0,0,0.1);
    }}
    """
else:
    bg_css = """
    .stApp {{
        background-color: #f3f4f6; /* Sleek light grey fallback */
    }}
    [data-testid="stSidebar"] {{
        background-color: #f3f4f6 !important;
        border-right: 1px solid #d1d5db;
    }}
    """

# ---------------- STYLES ---------------- #
st.markdown(f"""
<style>
/* 1. Global Font: Times New Roman */
html, body, [class*="css"] {{
    font-family: 'Times New Roman', Times, serif !important;
}}

/* Sidebar History Buttons Typography Fix */
.stButton button p {{
    font-family: 'Times New Roman', Times, serif !important;
}}

/* 2. Cohesive Background */
{bg_css}

/* 3. Header Styling */
.header {{
    background: linear-gradient(135deg, #1e3a8a, #3b82f6);
    color: white;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    font-size: 28px;
    font-weight: bold;
    margin-bottom: 25px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    letter-spacing: 1px;
}}

/* 4. Chat Bubble Styling (Proper Shapes) */
div[data-testid="stChatMessage"] {{
    background-color: transparent !important;
}}

/* Default (Bot) */
div[data-testid="stChatMessageContent"] {{
    background-color: rgba(255, 255, 255, 0.95) !important;
    color: #000000 !important;
    border-radius: 0px 20px 20px 20px !important; /* Flat top-left */
    padding: 14px 18px !important;
    box-shadow: 0 4px 10px rgba(0,0,0,0.06) !important;
    margin-bottom: 5px;
}}

/* User Bubble (Right Aligned via :has) */
div[data-testid="stChatMessage"]:has(.user-anchor) {{
    display: flex;
    flex-direction: row-reverse;
}}
div[data-testid="stChatMessage"]:has(.user-anchor) div[data-testid="stChatMessageContent"] {{
    background-color: #3b82f6 !important; /* iMessage Blue */
    color: #ffffff !important;
    border-radius: 20px 0px 20px 20px !important; /* Flat top-right */
}}

/* Avatar spacing fix for row-reverse */
div[data-testid="stChatMessage"]:has(.user-anchor) div[data-testid="stChatMessageAvatar"] {{
    margin-left: 12px;
    margin-right: 0px;
}}

/* Hide Streamlit default UI elements */
#MainMenu {{visibility: hidden;}}
footer {{visibility: hidden;}}
header {{visibility: hidden;}}
</style>
""", unsafe_allow_html=True)

# ---------------- STATE MANAGEMENT ---------------- #
if "history" not in st.session_state:
    st.session_state.history = []

if "current_chat_id" not in st.session_state:
    st.session_state.current_chat_id = "Chat 1"

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- SIDEBAR ---------------- #
with st.sidebar:
    st.header("⚙️ Settings")
    selected_language = st.selectbox(
        "Preferred Language",
        ("Python", "Java", "C++", "JavaScript", "C#", "Go")
    )
    
    st.divider()
    
    st.header("💬 Conversations")
    # New Chat Button
    if st.button("➕ New Chat", use_container_width=True):
        if len(st.session_state.messages) > 0:
            st.session_state.history.append({
                "id": st.session_state.current_chat_id,
                "messages": list(st.session_state.messages)
            })
        st.session_state.current_chat_id = f"Chat {len(st.session_state.history) + 1}"
        st.session_state.messages = []
        st.rerun()
        
    st.subheader("🕰️ History")
    # History panel
    if not st.session_state.history:
        st.caption("No past chats yet.")
        
    for past_chat in st.session_state.history:
        # Save current chat unconditionally before switching if there are messages
        if st.button(past_chat["id"], key=past_chat["id"], use_container_width=True):
            if len(st.session_state.messages) > 0 and st.session_state.current_chat_id != past_chat["id"]:
                found = False
                for c in st.session_state.history:
                    if c["id"] == st.session_state.current_chat_id:
                        c["messages"] = list(st.session_state.messages)
                        found = True
                        break
                if not found:
                    st.session_state.history.append({
                        "id": st.session_state.current_chat_id,
                        "messages": list(st.session_state.messages)
                    })
            # Switch to past chat
            st.session_state.current_chat_id = past_chat["id"]
            st.session_state.messages = list(past_chat["messages"])
            st.rerun()

# ---------------- MAIN APP ---------------- #
st.markdown('<div class="header">🤖 Algomentor AI</div>', unsafe_allow_html=True)

# Display Messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="🤖" if msg["role"] == "bot" else "🧑‍💻"):
        if msg["role"] == "user":
            st.markdown('<div class="user-anchor"></div>', unsafe_allow_html=True)
        st.markdown(msg["content"])

# User Input
if user_input := st.chat_input("Enter your DSA problem..."):
    # Immediately render User message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown('<div class="user-anchor"></div>', unsafe_allow_html=True)
        st.markdown(user_input)

    # Render Bot's streaming response
    with st.chat_message("bot", avatar="🤖"):
        response = st.write_stream(detect_algorithm(user_input, st.session_state.messages, selected_language))

    st.session_state.messages.append({"role": "bot", "content": response})