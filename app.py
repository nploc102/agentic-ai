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
    ]
}

# TODO: List the conversations
active = "Test 1"

with st.sidebar:
    st.markdown(
        """
        <style>
        [data-testid="stSidebar"] [data-testid="stVerticalBlock"] { gap: .15rem !important; }
        [data-testid="stSidebar"] .stButton > button {
            border-color: transparent !important;
            justify-content: flex-start !important;
            min-height: 1.8rem !important;
            padding: .2rem .5rem !important;
        }
        [data-testid="stSidebar"] .stButton > button[kind="tertiary"] { background: transparent !important; }
        [data-testid="stSidebar"] .stButton > button[kind="tertiary"]:hover { background: #ECECEA !important; color: inherit !important; }
        [data-testid="stSidebar"] .stButton > button[kind="secondary"] { background: #E4E4E2 !important; }
        [data-testid="stSidebar"] .stButton > button[kind="secondary"] p { font-weight: 700 !important; }
        [data-testid="stSidebar"] .stButton > button :is(div, p) {
            width: 100% !important;
            justify-content: flex-start !important;
            text-align: left !important;
            margin: 0 !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    for item in ["Test 1", "Test 2"]:
        st.button(item, type="secondary" if item == active else "tertiary", width="stretch", icon=":material/chat:")

pg = st.navigation(pages)
pg.run()