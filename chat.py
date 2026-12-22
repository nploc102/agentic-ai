import streamlit as st
import time

def chat():
    # TODO: set max_upload_size
    prompt = st.chat_input(placeholder="Ask me!", accept_file="directory", accept_audio=True, submit_mode="stop")
    if prompt:
        user = st.chat_message("user")
        user.write(f"{prompt}")
        time.sleep(10)