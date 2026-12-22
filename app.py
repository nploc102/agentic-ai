import streamlit as st
from auth import auth
from chat import chat

if "user" not in st.session_state:
    st.session_state.user = None

def dashboard():
    st.title("Dashboard")

pages = {
    f"{st.session_state.user}" if st.session_state.user != None else "Account": [
        st.Page(auth, title=f"Settings" if st.session_state.user != None else "Authentication", icon=":material/person:"),
        st.Page(dashboard, title="Dashboard", icon=":material/dashboard:")
    ],
    "Conversations": [
        st.Page(chat, title="Chat", icon=":material/chat:")
    ]
}

pg = st.navigation(pages)
pg.run()