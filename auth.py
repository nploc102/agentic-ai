import streamlit as st

st.space("xlarge")

with st.container(horizontal_alignment="center"):
    with st.container(width=450, border=True):
        st.title("Authentication", text_alignment="center")

        with st.form(key="auth", border=False):
            st.text_input(label="Username:")
            st.text_input(label="Password:", type="password")

            with st.container(horizontal_alignment="right"):
                submit = st.form_submit_button(label="Submit", width=80)
            if submit:
                st.markdown(":green[Success!]")