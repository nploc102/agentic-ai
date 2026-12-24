import secrets
import sqlite3
import streamlit as st
import time
from streamlit_cookies_controller import CookieController

controller = CookieController()

def restore():
    if st.session_state.user != None:
        return

    token = st.context.cookies.get("token")
    if not token:
        return

    conn = sqlite3.connect("./database.db")
    cursor = conn.cursor()
    cursor.execute("SELECT users.username FROM sessions JOIN users ON users.id = sessions.user_id WHERE sessions.token = ?", [token])
    data = cursor.fetchone()
    conn.close()
    if data:
        st.session_state.user = data[0]

def signed_in(username):
    token = secrets.token_urlsafe(32)

    conn = sqlite3.connect("./database.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE username = ?", [username])
    user_id = cursor.fetchone()[0]
    cursor.execute("INSERT INTO sessions (token, user_id) VALUES (?, ?)", [token, user_id])
    conn.commit()
    conn.close()

    controller.set("token", token)
    time.sleep(1)
    st.session_state.user = username
    st.rerun()

def signed_out():
    token = st.context.cookies.get("token")
    if token:
        conn = sqlite3.connect("./database.db")
        cursor = conn.cursor()
        cursor.execute("DELETE FROM sessions WHERE token = ?", [token])
        conn.commit()
        conn.close()
        controller.remove("token")
        time.sleep(1)

    st.session_state.user = None
    st.session_state.active_conversation_id = None
    st.rerun()
