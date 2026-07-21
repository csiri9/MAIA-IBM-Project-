import streamlit as st

from pages.home import home
from pages.analysis import analysis
from pages.results import results


# Page Configuration


st.set_page_config(
    page_title="MAIA",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# Initialize Session State


if "page" not in st.session_state:
    st.session_state.page = "home"


# Navigation


if st.session_state.page == "home":
    home()

elif st.session_state.page == "analysis":
    analysis()
    

elif st.session_state.page == "results":
    results()