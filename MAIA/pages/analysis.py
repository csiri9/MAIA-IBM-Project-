import streamlit as st
import time


def load_css():

    with open("styles/style.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


def analysis():

    load_css()

    
    col_back, col_title = st.columns([1, 8])

    with col_back:

        if st.button("⬅ Back"):

            st.session_state.page = "home"

            st.rerun()

    st.markdown(
        """
        <div class="glass">

        <div class="title" style="
        font-size:52px;
        margin-top:0px;
        ">
        Marine Analysis Portal
        </div>

        <div class="subtitle" style="
        font-size:22px;
        margin-top:-10px;
        ">
        Enter the marine ecosystem parameters below
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

   

    left, right = st.columns(2)

    with left:

        st.markdown("### 🌡 Ocean Temperature")

        temperature = st.slider(
            "",
            min_value=15.0,
            max_value=40.0,
            value=26.0,
            step=0.1,
            key="temp"
        )

        st.markdown("### 🗑 Plastic Density")

        plastic_density = st.slider(
            "",
            0,
            100,
            40,
            key="plastic"
        )

        st.markdown("### 💧 Water pH")

        water_ph = st.slider(
            "",
            6.5,
            9.0,
            8.1,
            step=0.1,
            key="ph"
        )

        st.markdown("### 🫧 Dissolved Oxygen")

        dissolved_oxygen = st.slider(
            "",
            0.0,
            12.0,
            7.0,
            step=0.1,
            key="oxygen"
        )

    with right:

        st.markdown("### 🪸 Coral Health")

        coral_health = st.slider(
            "",
            0,
            100,
            80,
            key="coral"
        )

        st.markdown("### 🐟 Fish Population")

        fish_population = st.slider(
            "",
            0,
            100,
            70,
            key="fish"
        )

        st.markdown("### 🌱 Biodiversity Index")

        biodiversity = st.slider(
            "",
            0,
            100,
            75,
            key="bio"
        )

        st.markdown("### ☣ Pollution Level")

        pollution_level = st.slider(
            "",
            0,
            100,
            30,
            key="pollution"
        )

    st.write("")
    st.write("")
       
    c1, c2, c3 = st.columns([2, 2, 2])

    with c2:

        if st.button(
            "🔍 ANALYZE ECOSYSTEM",
            use_container_width=True
        ):

            loading_box = st.empty()

            loading_box.info("🌊 Connecting to Ocean Database...")
            time.sleep(0.8)

            loading_box.info("🪸 Loading Coral Health Models...")
            time.sleep(0.8)

            loading_box.info("🐟 Scanning Marine Ecosystem...")
            time.sleep(0.8)

            loading_box.info("🤖 Initializing AI Prediction Engine...")
            time.sleep(0.8)

            loading_box.success("✅ Analysis Complete!")
            time.sleep(0.7)

            loading_box.empty()


            st.session_state.user_data = {

                "temperature": temperature,
                "plastic_density": plastic_density,
                "water_ph": water_ph,
                "dissolved_oxygen": dissolved_oxygen,
                "coral_health": coral_health,
                "fish_population": fish_population,
                "biodiversity": biodiversity,
                "pollution_level": pollution_level

            }

           

            st.session_state.page = "results"

            st.rerun()