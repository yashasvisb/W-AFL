import streamlit as st
import pandas as pd
import numpy as np

# --- PAGE CONFIG ---
st.set_page_config(page_title="W-AFL Risk Dashboard", layout="wide")

# --- CUSTOM CSS ---
st.markdown("""
    <style>
    .main { background-color: #F8F9FA; }
    .metric-box {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #e0e0e0;
        text-align: center;
        color: black !important;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .metric-label { font-size: 18px; margin-bottom: 10px; }
    .metric-value { font-size: 28px; }
    </style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.title("🌊 W-AFL: Risk-Adjusted Lending Portal")
st.caption("Satellite-Verified Hydrological Risk Engine | RBI 2024 Compliance Layer")
st.divider()

# --- SIDEBAR INPUTS ---
st.sidebar.header("🏭 Industry & Borrower Details")

# --- INDUSTRY SELECTION ---
industry = st.sidebar.selectbox(
    "Select Industry",
    [
        "Select...",
        "Textile",
        "Pharmaceutical",
        "Logistics",
        "Other"
    ]
)

# Only show borrower options if industry is selected
borrower_name = None
if industry != "Select...":
    borrower_options = {
        "Textile": ["Textile Mills Ltd (High Intensity)"],
        "Pharmaceutical": ["Clean-Pharma Corp (Mid Intensity)"],
        "Logistics": ["Safe-Storage Logistix (Low Intensity)"],
        "Other": ["Generic Borrower A", "Generic Borrower B"]
    }
    borrower_name = st.sidebar.selectbox(
        "Select Borrower Persona",
        borrower_options.get(industry, ["Select Industry First"])
    )

    # Other loan inputs
    loan_amt = st.sidebar.slider("Loan Amount (INR Crores)", 5, 100, 25)
    base_rate = 9.50

    st.sidebar.divider()
    st.sidebar.header("📡 Live Risk Variables")
    water_stress = st.sidebar.slider("Local Aquifer Stress (Satellite Data)", 0, 100, 40)
    zld_status = st.sidebar.toggle("Zero Liquid Discharge (ZLD) Installed")

    # --- LOGIC ENGINE ---
    afl_score = 100 - (water_stress * 0.8)
    if zld_status:
        afl_score += 15
    afl_score = min(max(afl_score, 0), 100)

    risk_adjustment = (100 - afl_score) * 0.015
    final_rate = base_rate + risk_adjustment
    if zld_status:
        final_rate -= 1.0

    # --- RISK CLASSIFICATION ---
    if afl_score < 40:
        risk_label = "HIGH RISK"
        risk_color = "#f8d7da"
    elif afl_score < 70:
        risk_label = "MODERATE RISK"
        risk_color = "#fff3cd"
    else:
        risk_label = "LOW RISK"
        risk_color = "#d4edda"

    # --- MAIN DASHBOARD (METRICS) ---
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
            <div class="metric-box">
                <div class="metric-label">AFL Score™</div>
                <div class="metric-value">{int(afl_score)}/100</div>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
            <div class="metric-box">
                <div class="metric-label">Risk-Adjusted Interest Rate</div>
                <div class="metric-value">{final_rate:.2f}%</div>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        yearly_interest = loan_amt * (final_rate / 100)
        st.markdown(f"""
            <div class="metric-box">
                <div class="metric-label">Annual Interest Income</div>
                <div class="metric-value">₹{yearly_interest:.2f} Cr</div>
            </div>
        """, unsafe_allow_html=True)

    st.divider()

    # --- RISK INDICATOR ---
    st.subheader("📊 Risk Classification")
    st.markdown(
        f"""
        <div style="
            padding: 20px;
            border-radius: 10px;
            background-color: {risk_color};
            color: black;
            font-size: 20px;
            font-weight: bold;
            text-align: center;
        ">
            {risk_label}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    # --- MAP & DATA PEDIGREE ---
    left_col, right_col = st.columns([2, 1])

    with left_col:
        st.subheader("📍 Geospatial Risk Visualization")
        map_data = pd.DataFrame({'lat': [28.61], 'lon': [77.20]})
        st.map(map_data, zoom=10)
        st.caption("Satellite Feed: NASA GRACE-FO + Sentinel-2 Overlays (Simulated)")

    with right_col:
        st.subheader("🔍 Data Pedigree")
        st.success("🛰️ Satellite: NASA GRACE Active")
        st.success("📡 IoT Feed: Cluster NCR-04 Online")
        st.info("📜 Regulatory: RBI 2024 Compliant")

        st.divider()
        st.write("**Risk Analysis Summary:**")

        if risk_label == "HIGH RISK":
            st.error("CRITICAL: Borrower operates in a severely water-stressed zone.")
        elif risk_label == "MODERATE RISK":
            st.warning("MONITOR: Moderate aquifer stress detected.")
        else:
            st.success("SAFE: Low hydrological risk exposure.")

# --- FOOTER ---
st.divider()
st.caption("Developed for Payload'26")
