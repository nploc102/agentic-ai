import streamlit as st
import bcrypt
import sqlite3

def signin():
    with st.form(key="sign-in", width=500, border=False):
        st.title("Sign in", text_alignment="center")
        username = st.text_input(label="Username", required=True)
        password = st.text_input(label="Password", type="password", required=True)
        with st.container(horizontal_alignment="right"):
            submit = st.form_submit_button(label="Enter", width=75)

        if submit:
            conn = sqlite3.connect("./data/users.db")
            cursor = conn.cursor()
            cursor.execute("SELECT password FROM users WHERE username = ?", [username])
            row = cursor.fetchone()
            if row == None:
                st.error("Invalid username or password.")
            else:
                password = password.encode("utf-8")
                if bcrypt.checkpw(password, row[0]):
                    st.success("Success!")
                    st.session_state.user = username
                    st.rerun()
                else:
                    st.error("Invalid username or password.")
            conn.close()

def signup():
    with st.form(key="sign-up", width=500, border=False):
        st.title("Sign up", text_alignment="center")
        username = st.text_input(label="Username", required=True, validate=(r"^[a-z0-9]+$", "Lowercase letters and numbers only."))
        password = st.text_input(label="Password", type="password", required=True)
        confirm_password = st.text_input(label="Confirm password", type="password", required=True)
        with st.container(horizontal_alignment="right"):
            submit = st.form_submit_button(label="Enter", width=75)

        if submit:
            if password != confirm_password:
                st.error("Passwords do not match.")
            else:
                conn = sqlite3.connect("./data/users.db")
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM users WHERE username = ?", [username])
                if cursor.fetchone():
                    st.error("Username was taken.")
                else:
                    password = password.encode("utf-8")
                    hash = bcrypt.hashpw(password=password, salt=bcrypt.gensalt())
                    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", [username, hash])
                    conn.commit()
                    st.success("Success!")
                    st.session_state.user = username
                    st.rerun()
                conn.close()

def auth():
    if st.session_state.user == None:
        with st.container(horizontal_alignment="center", border=True):
            type = st.segmented_control(label="Authentication", label_visibility="hidden", options=["Sign in", "Sign up"], default="Sign in", width=500)
            # print(type)
            if type == "Sign in":
                signin()
            else:
                signup()
    else:
        ...