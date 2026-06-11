import streamlit as st
import pandas as pd
import os

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Smart Waste Dashboard",
    page_icon="🗑️",
    layout="wide"
)

st.title("🗑️ Smart Waste Management Dashboard")

CSV_FILE = "data/bin_log.csv"

# -----------------------------
# Check File Exists
# -----------------------------
if not os.path.exists(CSV_FILE):
    st.error("No data found. Run main.py first.")
    st.stop()

# -----------------------------
# Load Data
# -----------------------------
try:
    df = pd.read_csv(CSV_FILE)

except Exception as e:
    st.error(f"Error reading CSV: {e}")
    st.stop()

# -----------------------------
# Validate Columns
# -----------------------------
required_columns = [
    "Timestamp",
    "Distance",
    "Fill",
    "Status",
    "Alert"
]

for col in required_columns:
    if col not in df.columns:
        st.error(
            f"Missing column '{col}' in CSV file.\n\n"
            f"Current Columns: {list(df.columns)}"
        )
        st.stop()

# -----------------------------
# Latest Record
# -----------------------------
latest = df.iloc[-1]

# -----------------------------
# Metrics
# -----------------------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Distance (cm)",
        round(float(latest["Distance"]), 2)
    )

with col2:
    st.metric(
        "Fill %",
        f"{round(float(latest['Fill']), 2)}%"
    )

with col3:
    st.metric(
        "Status",
        latest["Status"]
    )

with col4:
    st.metric(
        "Alert",
        latest["Alert"]
    )

# -----------------------------
# Charts
# -----------------------------
st.subheader("Fill Percentage Trend")

st.line_chart(df["Fill"])

st.subheader("Distance Trend")

st.line_chart(df["Distance"])

# -----------------------------
# Recent Records
# -----------------------------
st.subheader("Recent Readings")

st.dataframe(
    df.tail(20),
    use_container_width=True
)

# -----------------------------
# Statistics
# -----------------------------
st.subheader("Statistics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Average Fill %",
        round(df["Fill"].mean(), 2)
    )

with col2:
    st.metric(
        "Maximum Fill %",
        round(df["Fill"].max(), 2)
    )

with col3:
    full_bins = len(df[df["Alert"] == "YES"])

    st.metric(
        "Full Bin Alerts",
        full_bins
    )