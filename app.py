# app.py
# The main Streamlit dashboard for SkyScope
# Run with: streamlit run app.py

import streamlit as st
import pandas as pd
import time
from fetcher import get_flights
from map_generator import create_map, save_map

# ─────────────────────────────────────────
# PAGE CONFIGURATION
# This must be the very first Streamlit command
# ─────────────────────────────────────────
st.set_page_config(
    page_title="SkyScope — Live Flight Tracker",
    page_icon="✈️",
    layout="wide"          # use full width of the screen
)

# ─────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────
st.title("✈️ SkyScope")
st.markdown("### Real-time flight tracker above Pune, India")
st.markdown("---")

# ─────────────────────────────────────────
# SIDEBAR — controls and info
# ─────────────────────────────────────────
st.sidebar.image(
    "https://upload.wikimedia.org/wikipedia/commons/thumb/4/41/Simple_globe.svg/240px-Simple_globe.svg.png",
    width=100
)
st.sidebar.title("SkyScope Controls")
st.sidebar.markdown("**Location:** Pimpri-Chinchwad, Pune")
st.sidebar.markdown("**Radius:** 100 km")
st.sidebar.markdown("**Data source:** OpenSky Network (free)")
st.sidebar.markdown("---")

# Auto-refresh toggle in sidebar
auto_refresh = st.sidebar.checkbox(
    "Auto-refresh every 30 seconds",
    value=False
)

# Manual refresh button
refresh = st.sidebar.button("🔄 Refresh Flights Now")

st.sidebar.markdown("---")
st.sidebar.markdown("Built with ❤️ by Rutuja")
st.sidebar.markdown("🔗 [GitHub](https://github.com/RutujaPK25/SkyScope)")

# ─────────────────────────────────────────
# FETCH FLIGHTS
# ─────────────────────────────────────────

# Show a loading spinner while fetching data
with st.spinner("Fetching live flights above Pune..."):
    flights = get_flights()

# ─────────────────────────────────────────
# METRICS ROW — top summary numbers
# ─────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)

# Count flights in air vs on ground
in_air    = [f for f in flights if not f["on_ground"]]
on_ground = [f for f in flights if f["on_ground"]]

# Average altitude of airborne flights
avg_alt = 0
if in_air:
    alts    = [f["altitude"] for f in in_air if f["altitude"]]
    avg_alt = round(sum(alts) / len(alts) * 3.28084) if alts else 0

# Average speed of airborne flights
avg_speed = 0
if in_air:
    speeds    = [f["velocity"] for f in in_air if f["velocity"]]
    avg_speed = round(sum(speeds) / len(speeds) * 3.6) if speeds else 0

with col1:
    st.metric(
        label="✈️ Total Flights",
        value=len(flights)
    )
with col2:
    st.metric(
        label="🛫 In Air",
        value=len(in_air)
    )
with col3:
    st.metric(
        label="📏 Avg Altitude",
        value=f"{avg_alt} ft"
    )
with col4:
    st.metric(
        label="💨 Avg Speed",
        value=f"{avg_speed} km/h"
    )

st.markdown("---")

# ─────────────────────────────────────────
# TWO COLUMN LAYOUT — map + table
# ─────────────────────────────────────────
left_col, right_col = st.columns([3, 2])  # map gets more space

with left_col:
    st.subheader("🗺️ Live Radar Map")

    if flights:
        # Save map to file then display it
        save_map(flights)

        # Read the HTML file and embed it in Streamlit
        with open("data/flights_map.html", "r", encoding="utf-8") as f:
            map_html = f.read()

        # Display the map — height 500px
        st.components.v1.html(map_html, height=500)
    else:
        st.info("No flights found above Pune right now. Try again in a few minutes!")

with right_col:
    st.subheader("📋 Flight Details")

    if flights:
        # Build a clean dataframe for display
        rows = []
        for f in flights:
            callsign  = f["callsign"].strip() if f["callsign"] else "Unknown"
            altitude  = round(f["altitude"] * 3.28084) if f["altitude"] else 0
            speed     = round(f["velocity"] * 3.6) if f["velocity"] else 0
            status    = "🟢 In Air" if not f["on_ground"] else "🔴 Ground"

            rows.append({
                "Flight":    callsign,
                "Country":   f["origin"],
                "Alt (ft)":  altitude,
                "Speed km/h": speed,
                "Status":    status
            })

        df = pd.DataFrame(rows)

        # Display as interactive table
        st.dataframe(
            df,
            use_container_width=True,
            height=400
        )

        # Download button — export flight data as CSV
        csv = df.to_csv(index=False)
        st.download_button(
            label="⬇️ Download as CSV",
            data=csv,
            file_name="pune_flights.csv",
            mime="text/csv"
        )
    else:
        st.info("No flight data to display.")

# ─────────────────────────────────────────
# AUTO REFRESH
# ─────────────────────────────────────────
if auto_refresh:
    st.sidebar.success("Auto-refresh is ON ✅")
    time.sleep(30)
    st.rerun()

if refresh:
    st.rerun()

# ─────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: grey; font-size: 13px;'>
    SkyScope — Built with Python, Streamlit & OpenSky API &nbsp;|&nbsp;
    Data refreshes every 30 seconds &nbsp;|&nbsp;
    Made with ❤️ in Pune, India
    </div>
    """,
    unsafe_allow_html=True
)