import streamlit as st
import os

from utils import predict_risk
from recommendation import generate_recommendations
from report import generate_pdf_report




def load_css():

    with open("styles/style.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )



def results():

    load_css()

    if "user_data" not in st.session_state:

        st.warning("No analysis available.")

        if st.button("⬅ Back"):

            st.session_state.page = "analysis"

            st.rerun()

        return

    data = st.session_state.user_data

    temperature = data["temperature"]
    plastic_density = data["plastic_density"]
    water_ph = data["water_ph"]
    dissolved_oxygen = data["dissolved_oxygen"]
    coral_health = data["coral_health"]
    fish_population = data["fish_population"]
    biodiversity = data["biodiversity"]
    pollution_level = data["pollution_level"]

    (
        risk_level,
        health_score,
        risk_percentage
    ) = predict_risk(

        temperature,
        plastic_density,
        water_ph,
        dissolved_oxygen,
        coral_health,
        fish_population,
        biodiversity,
        pollution_level

    )

    recommendation_data = generate_recommendations(

        risk_level,
        health_score,
        temperature,
        plastic_density,
        dissolved_oxygen,
        coral_health,
        biodiversity

    )

    priority = recommendation_data["priority"]
    status = recommendation_data["status"]
    threats = recommendation_data["threats"]
    recommendations = recommendation_data["recommendations"]

    

    col_back, col_title = st.columns([1, 8])

    with col_back:

        if st.button("⬅ Back"):

            st.session_state.page = "analysis"

            st.rerun()

    st.markdown(
        """
        <div class="glass">

        <div class="title"
        style="
        font-size:52px;
        margin-top:0px;
        ">
        Marine Assessment Report
        </div>

        <div class="subtitle"
        style="
        font-size:22px;
        margin-top:-10px;
        ">
        AI Powered Marine Ecosystem Assessment
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

   
    card1, card2, card3 = st.columns(3)

    with card1:

        st.metric(
            "🌊 Risk Level",
            risk_level
        )

    with card2:

        st.metric(
            "❤️ Health Score",
            f"{health_score}/100"
        )

    with card3:

        st.metric(
            "⚠ Priority",
            priority
        )

    st.write("")

    st.subheader("📈 AI Prediction Confidence")

    if risk_percentage is not None:

        st.progress(int(risk_percentage))

        st.success(
            f"Confidence : {risk_percentage}%"
        )

    else:

        st.info(
            "Prediction probability is unavailable for this model."
        )

    st.write("")
       
    st.subheader("📋 Ecosystem Parameters")

    left, right = st.columns(2)

    with left:

        st.info(f"🌡 Ocean Temperature : {temperature} °C")
        st.info(f"🗑 Plastic Density : {plastic_density}")
        st.info(f"💧 Water pH : {water_ph}")
        st.info(f"🫧 Dissolved Oxygen : {dissolved_oxygen} mg/L")

    with right:

        st.info(f"🪸 Coral Health : {coral_health}")
        st.info(f"🐟 Fish Population : {fish_population}")
        st.info(f"🌱 Biodiversity Index : {biodiversity}")
        st.info(f"☣ Pollution Level : {pollution_level}")

    st.write("")

    

    st.subheader("⚠ Threat Analysis")

    if len(threats) == 0:

        st.success("✅ No major environmental threats detected.")

    else:

        for threat in threats:

            st.error(f"⚠ {threat}")

    st.write("")

    

    st.subheader("💡 AI Conservation Recommendations")

    for recommendation in recommendations:

        st.success(f"✅ {recommendation}")

    st.write("")


    st.subheader("🤖 AI Assessment Summary")

    if risk_level == "High":

        st.error(
            f"""
### 🚨 Critical Ecosystem Alert

The AI model predicts a **HIGH environmental risk**.

**Current Ecosystem Status:** {status}

**Health Score:** {health_score}/100

Immediate conservation measures are strongly recommended to
prevent further degradation of the marine ecosystem.
"""
        )

    elif risk_level == "Medium":

        st.warning(
            f"""
### ⚠ Moderate Environmental Risk

The ecosystem is under moderate stress.

**Current Ecosystem Status:** {status}

**Health Score:** {health_score}/100

Continuous monitoring and preventive conservation
actions are recommended.
"""
        )

    else:

        st.success(
            f"""
### 🌊 Healthy Marine Ecosystem

The AI model predicts a **LOW environmental risk**.

**Current Ecosystem Status:** {status}

**Health Score:** {health_score}/100

The ecosystem appears healthy.
Continue regular monitoring to maintain stability.
"""
        )

    st.write("")
       
    pdf_file = "Marine_Report.pdf"

    generate_pdf_report(
        pdf_file,
        risk_level,
        health_score,
        priority,
        status,
        threats,
        recommendations
    )

    st.write("")
    st.write("")

    
    st.subheader("📄 Export Report")

    if os.path.exists(pdf_file):

        with open(pdf_file, "rb") as pdf:

            st.download_button(
                label="📥 Download Marine Assessment Report",
                data=pdf,
                file_name="Marine_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

    st.write("")
    st.write("")

    

    left, center, right = st.columns([2, 2, 2])

    with center:

        if st.button(
            "🔄 ANALYZE ANOTHER ECOSYSTEM",
            use_container_width=True
        ):

            if "user_data" in st.session_state:

                del st.session_state["user_data"]

            st.session_state.page = "analysis"

            st.rerun()

    st.write("")
    st.write("")

   

    st.divider()

    st.markdown("     ## 🌊 MAIA - Marine AI for Intelligent Action")

    st.caption("       Protecting Marine Ecosystems Through Artificial Intelligence")
