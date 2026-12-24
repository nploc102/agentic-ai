import streamlit as st
import time
import bcrypt
import sqlite3

def check(username, password):
    conn = sqlite3.connect("./database.db")
    conn.execute("PRAGMA foreign_keys = ON;")
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM users WHERE username = ?", [username])
    row = cursor.fetchone()
    conn.close()
    if row == None:
        return False
    else:
        password = password.encode("utf-8")
        if bcrypt.checkpw(password, row[0]):
            return True
        else:
            return False

def signin():
    with st.form(key="sign-in", width=500, border=False):
        st.title("Sign in", text_alignment="center")
        username = st.text_input(label="Username", required=True, icon=":material/account_circle:")
        password = st.text_input(label="Password", type="password", required=True, icon=":material/lock:")
        with st.container(horizontal_alignment="right"):
            submit = st.form_submit_button(label="Enter", width=75)

        if submit:
            if check(username, password):
                st.success("Success!")
                time.sleep(0.5)
                st.session_state.user = username
                st.rerun()
            else:
                st.error("Invalid username or password.")

def signup():
    with st.form(key="sign-up", width=500, border=False):
        st.title("Sign up", text_alignment="center")
        username = st.text_input(label="Username", required=True, validate=(r"^[a-z0-9]+$", "Lowercase letters and numbers only."), icon=":material/account_circle:")
        password = st.text_input(label="Password", type="password", required=True, icon=":material/lock:")
        confirm_password = st.text_input(label="Confirm password", type="password", required=True, icon=":material/lock:")
        with st.container(horizontal_alignment="right"):
            submit = st.form_submit_button(label="Enter", width=75)

        if submit:
            if password != confirm_password:
                st.error("Passwords do not match.")
            else:
                conn = sqlite3.connect("./database.db")
                conn.execute("PRAGMA foreign_keys = ON;")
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

def setting():
    st.title("Information")
    username = st.text_input(label="Username", placeholder=f"{st.session_state.user}", icon=":material/account_circle:")
    if username and st.session_state.user != None:
        conn = sqlite3.connect("./database.db")
        conn.execute("PRAGMA foreign_keys = ON;")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ?", [username])
        if cursor.fetchone() and username != st.session_state.user:
            st.error("Username was taken.")
        else:
            cursor.execute("UPDATE users SET username = ? WHERE username = ?", [username, st.session_state.user])
            conn.commit()
            st.session_state.user = username
            st.success(f"Changed username to {username}")
            st.rerun()
        conn.close()

    if "change_pw" not in st.session_state:
        st.session_state.change_pw = False

    if "request_delete" not in st.session_state:
        st.session_state.request_delete = False

    with st.container(horizontal=True, horizontal_alignment="right"):
        change = st.button(label="Change password", width=150)
        delete = st.button(label="Delete account", width=150, type="primary")

    if change and st.session_state.user != None:
        st.session_state.request_delete = False
        st.session_state.change_pw = True
        st.rerun()

    if st.session_state.change_pw:
        with st.form(key="change-password", border=False):
            current = st.text_input(label="Current password", type="password", required=True, icon=":material/lock:")
            new = st.text_input(label="New password", type="password", required=True, icon=":material/lock:")
            confirm_password = st.text_input(label="Confirm new password", type="password", required=True, icon=":material/lock:")
            with st.container(horizontal_alignment="right"):
                update = st.form_submit_button(label="Update", width=75)
                
        if update:
            if check(st.session_state.user, current):
                if new == confirm_password:
                    conn = sqlite3.connect("./database.db")
                    conn.execute("PRAGMA foreign_keys = ON;")
                    cursor = conn.cursor()
                    new = new.encode("utf-8")
                    hash = bcrypt.hashpw(password=new, salt=bcrypt.gensalt())
                    cursor.execute("UPDATE users SET password = ? WHERE username = ?", [hash, st.session_state.user])
                    conn.commit()
                    conn.close()
                    st.success("Success!")
                    time.sleep(0.5)
                    st.session_state.change_pw = False
                    st.rerun()
                else:
                    st.error("New passwords do not match.")
            else:
                st.error("Invalid current password.")

    if delete and st.session_state.user != None:
        st.session_state.change_pw = False
        st.session_state.request_delete = True
        st.rerun()

    if st.session_state.request_delete:
        with st.form(key="account-deletion", border=False):
            password = st.text_input(label="Password", type="password", required=True, icon=":material/lock:")
            with st.container(horizontal_alignment="right"):
                request = st.form_submit_button(label="Request", width=75)

        if request:
            if check(st.session_state.user, password):
                conn = sqlite3.connect("./database.db")
                conn.execute("PRAGMA foreign_keys = ON;")
                cursor = conn.cursor()
                cursor.execute("DELETE FROM users WHERE username = ?", [st.session_state.user])
                conn.commit()
                conn.close()
                st.success("Success!")
                time.sleep(0.5)
                st.session_state.user = None
                st.session_state.request_delete = False
                st.rerun()
            else:
                st.error("Invalid password.")

def auth():
    # setting()
    if st.session_state.user == None:
        with st.container(horizontal_alignment="center", border=False):
            type = st.segmented_control(label="Authentication", label_visibility="hidden", options=["Sign in", "Sign up"], default="Sign in", width=500)
            # print(type)
            if type == "Sign in":
                signin()
            else:
                signup()
    else:
        setting()