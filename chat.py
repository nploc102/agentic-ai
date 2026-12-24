import streamlit as st
import sqlite3

def chat(conversation_id = None):
    conn = sqlite3.connect("./database.db")
    conn.execute("PRAGMA foreign_keys = ON;")
    cursor = conn.cursor()

    if conversation_id != None:
        cursor.execute("SELECT role, content FROM messages WHERE conversation_id = ? ORDER BY created_at ASC", [conversation_id])
        data = cursor.fetchall()
        for role, content in data:
            st.chat_message(name=role).write(f"{content}")
    
    # TODO: set max_upload_size
    prompt = st.chat_input(placeholder="Ask me anything!", accept_file="directory", accept_audio=True, submit_mode="stop")
    if prompt:
        user = st.chat_message("user")
        user.write(f"{prompt}")
        st.chat_message(name="assistant").write(f"{prompt["text"]}")
        st.chat_message(name="assistant").write(f"{prompt["files"]}")
        st.chat_message(name="assistant").write(f"{prompt["audio"]}")

    conn.close()