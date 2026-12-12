from sqlalchemy import text
import bcrypt
import streamlit as st

conn = st.connection("users_db", type="sql")

with conn.session as s:
    s.execute(text("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL
        );
    """))
    s.commit()

st.space("xlarge")

def login(username, password):
    df = conn.query("SELECT * FROM users WHERE username = :username",
                     params={"username": username})
    if df.empty:
        return False
        
    if bcrypt.checkpw(bytes(password, "utf-8"), df.iloc[0]["password"]):
        return True
    else:
        return False

with st.container(horizontal_alignment="center"):
    with st.container(width=450, border=True):
        st.title("Authentication", text_alignment="center")

        with st.form(key="auth", border=False):
            username = st.text_input(label="Username:", required=True)
            password = st.text_input(label="Password:", type="password", required=True)

            with st.container(horizontal_alignment="right"):
                submit = st.form_submit_button(label="Submit", width=80)
            if submit:
                if login(username, password):
                    st.markdown(":green[Success!]")
                else:
                    st.markdown(":red[Invalid username or password.]")