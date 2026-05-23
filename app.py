import streamlit as st


pages = [
    st.Page("Home.py", title="Home"),
    st.Page("pages/Device Crashken.py", title="Device Crashken"),
    st.Page("pages/Gerador SQL.py", title="Gerador SQL"),
]

st.navigation(pages).run()

