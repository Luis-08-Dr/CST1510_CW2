import streamlit as st
import pandas as pd

if "users" not in st.session_state:
    st.session_state.users = {}     # username -> hashed password



def register(username, password):
    if username in st.session_state.users:
        return False
    st.session_state.users[username] = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    return True


with st.form("register_form"):
    new_username = st.text_input("Choose a username")
    new_password = st.text_input("Choose a password", type="password")
    submitted = st.form_submit_button("Register")

