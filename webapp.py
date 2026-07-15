import streamlit as st
import plotly.graph_objects as go

from core.engine import analyze_process, compare_scenarios


# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="GreenOps Clean SDG",
    page_icon="🌱",
    layout="wide"
)


# -----------------------------
# DEFAULT VALUES
# -----------------------------
defaults = {
    "waste_tpd": 50.0,
    "plastic_quality": 65,
    "temperature": 850,
    "steam_ratio": 0.8,
    "oxygen_ratio": 0.35,
    "renewable_share": 45,
}


# -----------------------------
# CHART FUNCTIONS
# -----------------------------
def build_gauge(score):
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            title={"text": "GreenOps Intelligence Score"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"thickness": 0.3},
            },
        )
    )
    fig.update_layout(height=320, margin=dict(l=20, r=20, t=50, b=20))
    return fig


def build_funnel():
    stages = [
        "Plastic Feed",
        "Pre-processing",
        "Gasifier",
        "Gas Cleaning",
        "Syngas",
        "Electricity",
    ]

    values = [100, 92, 82, 77, 72, 61]

    fig = go.Figure(
        go.Funnel(
            y=stages,
            x=values,
            textinfo="value+percent initial",
        )
    )

    fig.update_layout(height=400)
    return fig


# -----------------------------
# INPUT FUNCTION
# -----------------------------
def process_inputs(prefix=""):
    col1, col2 = st.columns(2)

    with col1:
        waste_tpd = st.number_input(
            "Waste Processing (TPD)",
            min_value=0.0,
            value=float(defaults["waste_tpd"]),
            key=f"{prefix}waste_tpd",
        )

        plastic_quality = st.slider(
            "Plastic Quality (%)",
            0,
            100,
            int(defaults["plastic_quality"]),
            key=f"{prefix}plastic_quality",
        )

        temperature = st.number_input(
            "Gasification Temperature (°C)",
            value=float(defaults["temperature"]),
            key=f"{prefix}temperature",
        )

    with col2:
        steam_ratio = st.number_input(
            "Steam Ratio",
            value=float(defaults["steam_ratio"]),
            key=f"{prefix}steam_ratio",
        )

        oxygen_ratio = st.number_input(
            "Oxygen Ratio",
            value=float(defaults["oxygen_ratio"]),
            key=f"{prefix}oxygen_ratio",
        )

        renewable_share = st.slider(
            "Renewable Energy Share (%)",
            0,
            100,
            int(defaults["renewable_share"]),
            key=f"{prefix}renewable_share",
        )

    return {
        "waste_tpd": waste_tpd,
        "plastic_quality": plastic_quality,
        "temperature": temperature,
        "steam_ratio": steam_ratio,
        "oxygen_ratio": oxygen_ratio,
        "renewable_share": renewable_share,
    }


# -----------------------------
# SIDEBAR NAVIGATION
# -----------------------------
st.sidebar.title("🌱 GreenOps")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Executive Dashboard",
        "Process Simulator",
        "Digital Twin",
        "Scenario Lab",
        "About",
    ],
)


# -----------------------------
# HOME PAGE
# -----------------------------
if page == "Home":

    st.title("🌱 GreenOps Clean SDG")

    st.subheader(
        "AI-powered intelligence for sustainable plastic waste "
        "gasification and clean energy optimization."
    )

    st.markdown("""
    ### Transforming Waste into Sustainable Energy

    GreenOps provides an intelligent platform to:

    - Analyze plastic waste gasification performance
    - Estimate clean-energy potential
    - Monitor sustainability indicators
    - Simulate operational parameters
    - Compare alternative operating scenarios

    Use the sidebar to explore the platform.
    """)


# -----------------------------
# EXECUTIVE DASHBOARD
# -----------------------------
elif page == "Executive Dashboard":

    st.title("📊 Executive Dashboard")

    result = analyze_process(**defaults)

    st.plotly_chart(
        build_gauge(result["score"]),
        use_container_width=True
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "GreenOps Score",
        f'{result["score"]:.2f}'
    )

    col2.metric(
        "Syngas Index",
        f'{result["syngas_index"]:.2f}'
    )

    col3.metric(
        "Energy Potential",
        f'{result["energy_mwh_day"]:.2f} MWh/day'
    )

    col4.metric(
        "Climate Index",
        f'{result["climate_index"]:.2f}'
    )

    st.subheader("Complete Analysis")
    st.json(result)


# -----------------------------
# PROCESS SIMULATOR
# -----------------------------
elif page == "Process Simulator":

    st.title("⚙️ Process Simulator")

    st.write(
        "Adjust the operating parameters to simulate "
        "the waste-to-energy process."
    )

    form = process_inputs("sim_")

    if st.button(
        "Run Simulation",
        type="primary",
        use_container_width=True
    ):

        result = analyze_process(**form)

        st.success("Simulation completed successfully.")

        st.plotly_chart(
            build_gauge(result["score"]),
            use_container_width=True
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "GreenOps Score",
            f'{result["score"]:.2f}'
        )

        col2.metric(
            "Syngas Index",
            f'{result["syngas_index"]:.2f}'
        )

        col3.metric(
            "Energy Potential",
            f'{result["energy_mwh_day"]:.2f} MWh/day'
        )

        col4.metric(
            "Climate Index",
            f'{result["climate_index"]:.2f}'
        )


# -----------------------------
# DIGITAL TWIN
# -----------------------------
elif page == "Digital Twin":

    st.title("🔄 Digital Twin")

    result = analyze_process(**defaults)

    st.write(
        "Visualization of the plastic waste-to-energy "
        "conversion process."
    )

    st.plotly_chart(
        build_funnel(),
        use_container_width=True
    )

    st.subheader("Current Process Performance")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "GreenOps Score",
        f'{result["score"]:.2f}'
    )

    col2.metric(
        "Syngas Index",
        f'{result["syngas_index"]:.2f}'
    )

    col3.metric(
        "Energy Potential",
        f'{result["energy_mwh_day"]:.2f} MWh/day'
    )


# -----------------------------
# SCENARIO LAB
# -----------------------------
elif page == "Scenario Lab":

    st.title("🧪 Scenario Comparison Lab")

    st.write(
        "Configure two different operational scenarios "
        "and compare their performance."
    )

    tab_a, tab_b = st.tabs(
        ["Scenario A", "Scenario B"]
    )

    with tab_a:
        form_a = process_inputs("a_")

    with tab_b:
        form_b = process_inputs("b_")

    if st.button(
        "Compare Scenarios",
        type="primary",
        use_container_width=True
    ):

        ra, rb, winner = compare_scenarios(
            form_a,
            form_b
        )

        st.success(
            f"🏆 Best Performing Scenario: {winner}"
        )

        metrics = [
            (
                "GreenOps Score",
                ra["score"],
                rb["score"],
            ),
            (
                "Syngas Index",
                ra["syngas_index"],
                rb["syngas_index"],
            ),
            (
                "Energy Potential (MWh/day)",
                ra["energy_mwh_day"],
                rb["energy_mwh_day"],
            ),
            (
                "Climate Index",
                ra["climate_index"],
                rb["climate_index"],
            ),
        ]

        st.subheader("Comparison Results")

        for metric, value_a, value_b in metrics:

            col1, col2, col3 = st.columns(
                [2, 1, 1]
            )

            col1.write(f"**{metric}**")
            col2.metric(
                "Scenario A",
                f"{value_a:.2f}"
            )
            col3.metric(
                "Scenario B",
                f"{value_b:.2f}"
            )


# -----------------------------
# ABOUT PAGE
# -----------------------------
elif page == "About":

    st.title("ℹ️ About GreenOps")

    st.markdown("""
    **GreenOps Clean SDG** is an intelligent sustainability
    platform designed to analyze and optimize plastic waste
    gasification processes.

    The platform combines:

    - Process simulation
    - Sustainability intelligence
    - Digital-twin visualization
    - Scenario comparison
    - Clean-energy performance analysis

    ### Sustainable Development Goals

    GreenOps supports:

    - **SDG 7:** Affordable and Clean Energy
    - **SDG 9:** Industry, Innovation and Infrastructure
    - **SDG 12:** Responsible Consumption and Production
    - **SDG 13:** Climate Action
    """)
```
