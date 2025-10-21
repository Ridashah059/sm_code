# --------------------------------------------------------------
#  Single Server Queue Simulation
# --------------------------------------------------------------

import streamlit as st
import pandas as pd
import math, random, time

# -------------------------------------------
# Random Exponential Generator
# -------------------------------------------
def exponential(rate):
    r = random.random()
    return -math.log(1 - r) / rate

# -------------------------------------------
# Simulation Core Logic
# -------------------------------------------
def simulate_queue(lmbda, mu, n_customers):
    interarrival = [exponential(lmbda) for _ in range(n_customers)]
    service = [exponential(mu) for _ in range(n_customers)]

    arrival = [interarrival[0]]
    for i in range(1, n_customers):
        arrival.append(arrival[i-1] + interarrival[i])

    start, depart, wait, syst = [], [], [], []
    start.append(arrival[0])
    depart.append(start[0] + service[0])
    wait.append(0)
    syst.append(service[0])

    for i in range(1, n_customers):
        s = max(arrival[i], depart[i-1])
        start.append(s)
        wait.append(s - arrival[i])
        d = s + service[i]
        depart.append(d)
        syst.append(d - arrival[i])

    df = pd.DataFrame({
        "Customer": range(1, n_customers + 1),
        "Arrival Time": [round(x, 3) for x in arrival],
        "Service Start": [round(x, 3) for x in start],
        "Service Time": [round(x, 3) for x in service],
        "Departure Time": [round(x, 3) for x in depart],
        "Waiting Time": [round(x, 3) for x in wait],
        "System Time": [round(x, 3) for x in syst],
    })

    stats = {
        "Average Waiting Time": sum(wait) / n_customers,
        "Average Service Time": sum(service) / n_customers,
        "Average System Time": sum(syst) / n_customers,
        "Server Utilization": lmbda / mu,
        "Total Simulation Time": depart[-1]
    }

    return df, stats


# --------------------------------------------------------------
#  Streamlit Web UI
# --------------------------------------------------------------
st.set_page_config(page_title="Queue Simulation", layout="wide")

# --- Custom Theme Styling ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&display=swap');

html, body, [class*="css"]  {
    font-family: 'Poppins', sans-serif;
}

body {
    transition: background 0.5s ease;
}

h1 {
    font-weight: 600;
    text-align: center;
    margin-top: 1rem;
}

.header {
    text-align: center;
    padding: 2rem 1rem;
    border-radius: 14px;
    color: white;
    animation: gradient 6s ease infinite;
    background: linear-gradient(270deg, #667eea, #764ba2);
    background-size: 400% 400%;
    margin-bottom: 1rem;
}
@keyframes gradient {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.container {
    background-color: var(--block-bg);
    border-radius: 12px;
    padding: 2rem;
    margin: auto;
    max-width: 950px;
    box-shadow: 0 6px 25px rgba(0,0,0,0.1);
    transition: all 0.3s ease;
}

.metric-box {
    background-color: var(--metric-bg);
    padding: 1rem;
    border-radius: 8px;
    text-align: center;
    box-shadow: 0 2px 6px rgba(0,0,0,0.05);
}
.metric-box b {
    font-weight: 500;
    color: var(--primary);
}
.metric-box span {
    font-size: 1.2rem;
    font-weight: 600;
}

hr {
    border-top: 1px solid var(--border);
    margin: 2rem 0;
}

[data-theme="light"] {
    --bg: #f9fafc;
    --text: #222;
    --primary: #3366ff;
    --block-bg: #ffffff;
    --metric-bg: #f6f8ff;
    --border: #e3e3e3;
}
[data-theme="dark"] {
    --bg: #0e1117;
    --text: #e8e8e8;
    --primary: #5ca1ff;
    --block-bg: #1a1e25;
    --metric-bg: #232833;
    --border: #333;
}
</style>
""", unsafe_allow_html=True)


# --- Theme Toggle ---
theme_mode = st.radio("Theme Mode", ["Light", "Dark"], horizontal=True)
theme = "light" if theme_mode == "Light" else "dark"
st.markdown(f"<body data-theme='{theme}'>", unsafe_allow_html=True)

# --- Header ---
st.markdown("<div class='header'><h1>Single Server Queue Simulation</h1><p style='font-size:1rem;opacity:0.9;'>A discrete-event simulation of queue systems using exponential interarrival and service rates.</p></div>", unsafe_allow_html=True)

# --- Main Container ---
st.markdown("<div class='container'>", unsafe_allow_html=True)

# --- Inputs ---
st.subheader("Simulation Parameters")
col1, col2, col3 = st.columns(3)
with col1:
    lmbda = st.number_input("Arrival Rate (λ)", min_value=0.1, value=1.0, step=0.1)
with col2:
    mu = st.number_input("Service Rate (μ)", min_value=0.1, value=2.5, step=0.1)
with col3:
    N = st.number_input("Number of Customers", min_value=5, value=20, step=1)

st.markdown("<hr>", unsafe_allow_html=True)
run = st.button("Run Simulation", use_container_width=True)

# --- Simulation Execution ---
if run:
    with st.spinner("Running simulation..."):
        time.sleep(0.8)
        df, stats = simulate_queue(lmbda, mu, N)

    st.success("Simulation completed successfully.")
    st.markdown("<hr>", unsafe_allow_html=True)

    # --- Metrics ---
    st.subheader("Summary Statistics")
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.markdown(f"<div class='metric-box'><b>Avg Waiting</b><br><span>{stats['Average Waiting Time']:.3f}</span></div>", unsafe_allow_html=True)
    c2.markdown(f"<div class='metric-box'><b>Avg Service</b><br><span>{stats['Average Service Time']:.3f}</span></div>", unsafe_allow_html=True)
    c3.markdown(f"<div class='metric-box'><b>Avg System</b><br><span>{stats['Average System Time']:.3f}</span></div>", unsafe_allow_html=True)
    c4.markdown(f"<div class='metric-box'><b>Utilization</b><br><span>{stats['Server Utilization']:.3f}</span></div>", unsafe_allow_html=True)
    c5.markdown(f"<div class='metric-box'><b>Total Time</b><br><span>{stats['Total Simulation Time']:.3f}</span></div>", unsafe_allow_html=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    # --- Table ---
    st.subheader("Detailed Results")
    st.dataframe(df, use_container_width=True, hide_index=True)

    # --- Charts ---
    st.markdown("<hr>", unsafe_allow_html=True)
    st.subheader("Visualization")
    colA, colB = st.columns(2)
    with colA:
        st.line_chart(df.set_index("Customer")[["Waiting Time"]], height=300)
    with colB:
        st.area_chart(df.set_index("Customer")[["System Time"]], height=300)

st.markdown("</div>", unsafe_allow_html=True)
