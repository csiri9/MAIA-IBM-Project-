import streamlit as st
import time


def load_css():
    with open("styles/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def home():

    load_css()

    st.markdown(
        """
<div class="home-container">



<div class="logo-row">

<span class="ocean-icon">🌊</span>

<span class="maia-title">
 MAIA
</span>

</div>

<div class="maia-subtitle">
Marine AI for Intelligent Action
</div>

<div class="divider"></div>

<div class="system-title">
AI Powered Marine Conservation System
</div>

<div class="divider"></div>

<div class="features">

Predict. Protect. Preserve Marine Ecosystems.

</div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.write("")

    col1, col2, col3 = st.columns([2, 2, 2])

    with col2:

        if st.button("🌊 ENTER PORTAL", use_container_width=True):

            with st.spinner("Initializing MAIA AI Engine..."):

                time.sleep(2)

            st.session_state.page = "analysis"
            st.rerun()