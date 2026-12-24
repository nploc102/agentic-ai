import streamlit as st
import sqlite3
from auth import auth
from chat import chat
from session import restore

if "user" not in st.session_state:
    st.session_state.user = None

restore()

if "active_conversation_id" not in st.session_state:
    st.session_state.active_conversation_id = None

def dashboard():
    st.title("Dashboard")

def view():
    chat(st.session_state.active_conversation_id)

chat_page = st.Page(view, title="Chat", visibility="hidden")

pages = {
    f"{st.session_state.user}" if st.session_state.user != None else "Account": [
        st.Page(auth, title=f"Settings" if st.session_state.user != None else "Authentication", icon=":material/person:"),
        st.Page(dashboard, title="Dashboard", icon=":material/dashboard:"),
        chat_page
    ]
}

def conversations():
    if st.session_state.user == None:
        return
    
    st.sidebar.button(label="New chat", width="stretch")
    
    conn = sqlite3.connect("./database.db")
    conn.execute("PRAGMA foreign_keys = ON;")
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE username = ?", [st.session_state.user])
    user_id = cursor.fetchone()[0]
    cursor.execute("SELECT id, title, updated_at FROM conversations WHERE user_id = ? ORDER BY updated_at DESC", [user_id])
    data = cursor.fetchall()

    with st.sidebar:
        st.markdown(
            """
            <style>
            [data-testid="stSidebar"] [data-testid="stVerticalBlock"] { gap: 0.35rem !important; }
            [data-testid="stSidebar"] [class*="st-key-conversation_"] .stButton > button {
                border-color: transparent !important;
                justify-content: flex-start !important;
                min-height: 1.0rem !important;
                height: 1.8rem !important;
                padding: .2rem .5rem !important;
                overflow: hidden !important;
            }
            [data-testid="stSidebar"] [class*="st-key-conversation_"] .stButton > button[kind="tertiary"] { background: transparent !important; }
            [data-testid="stSidebar"] [class*="st-key-conversation_"] .stButton > button[kind="tertiary"]:hover { background: #ECECEA !important; color: inherit !important; }
            [data-testid="stSidebar"] [class*="st-key-conversation_"] .stButton > button[kind="secondary"] { background: #E4E4E2 !important; }
            [data-testid="stSidebar"] [class*="st-key-conversation_"] .stButton > button[kind="secondary"] p { font-weight: 600 !important; }
            [data-testid="stSidebar"] [class*="st-key-conversation_"] .stButton > button :is(div, p) {
                width: 100% !important;
                justify-content: flex-start !important;
                text-align: left !important;
                margin: 0 !important;
                white-space: nowrap !important;
                overflow: hidden !important;
                text-overflow: ellipsis !important;
                font-size: 14px !important;
            }
            </style>
            """,
            unsafe_allow_html=True,
        )

        for id, title, updated_at in data:
            active = st.session_state.active_conversation_id
            if st.button(label=f"{title}", type="secondary" if id == active else "tertiary", width="stretch", key=f"conversation_{id}", icon=":material/chat:"):
                st.session_state.active_conversation_id = id
                st.switch_page(chat_page)

conversations()

pg = st.navigation(pages)
pg.run()