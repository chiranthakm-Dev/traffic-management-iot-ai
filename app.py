"""
AI & IoT-Based Traffic Management System
---------------------------------------

IMPORTANT NOTE:
This public dashboard uses SIMULATED sensor inputs for demonstration purposes.

- Real hardware sensors (IR, Ultrasonic, Radar) are implemented using Arduino
- Sensor logic and circuit diagrams are documented in the /hardware folder
- AI video analysis (YOLOv5) is implemented separately in the /ai folder

This design ensures safe public deployment while preserving real-world architecture.
"""
import streamlit as st
import random
import pandas as pd
from datetime import datetime
from streamlit_autorefresh import st_autorefresh
import altair as alt

# --- Page config & CSS ---
st.set_page_config(page_title="🚦 Traffic Dashboard", layout="wide")
st.info("ℹ️ Public demo uses simulated sensor data. Real IoT integration (IR, Ultrasonic, Radar) is implemented via Arduino and documented separately.")
st.markdown("""
<style>
body {
  background: linear-gradient(120deg, #f0f4f8, #e2ecf3);
}
.header {
  background: url('https://images.unsplash.com/photo-1501594907352-04cda38ebc29?auto=format&fit=crop&w=1400&q=80') no-repeat center;
  background-size: cover;
  padding: 3rem; border-radius: 1rem;
  text-align: center; color: white;
  font-family: 'Poppins', sans-serif;
  box-shadow: 0 4px 30px rgba(0,0,0,0.1);
}
.card {
  background: white; color: #333;
  border-radius: 10px; padding: 1rem;
  box-shadow: 0 2px 10px rgba(0,0,0,0.05);
  text-align: center; margin-bottom: 0.5rem;
}
</style>
""", unsafe_allow_html=True)

# --- Data simulators ---
def simulate_traffic_data():
    d = random.randint(5, 50)
    s = random.uniform(10, 80)
    p = random.randint(50, 150)
    eta = (d / 10) * 3
    return d, s, p, eta

def simulate_weather():
    conds = ["Sunny","Cloudy","Rainy","Windy","Foggy","Stormy"]
    return random.choice(conds), random.uniform(18,35), random.randint(30,90), random.uniform(0.5,5.0)

# --- Session history ---
if "history" not in st.session_state:
    st.session_state.history = pd.DataFrame(columns=["time","density","speed","pollution"])

# --- Static location ---
ADDRESS = "123 Main Street, Bangalore, India"

# --- Sidebar & Header ---
view = st.sidebar.selectbox("🔎 View", ["User Dashboard","Admin Dashboard","Traffic & Weather"])
st.markdown('<div class="header"><h1>Real-Time Traffic Management</h1></div>', unsafe_allow_html=True)

# --- USER DASHBOARD ---
if view == "User Dashboard":
    st_autorefresh(interval=3000, key="usr")
    d, s, p, eta = simulate_traffic_data()
    now = datetime.now().strftime("%H:%M:%S")
    st.session_state.history.loc[len(st.session_state.history)] = [now, d, s, p]
    df = st.session_state.history.tail(20).set_index("time")

    # Cards
    cols = st.columns(4)
    for col, (label, val, unit) in zip(cols, [
        ("Density",f"{d}","veh/min"),
        ("Speed",f"{s:.1f}","km/h"),
        ("ETA",f"{eta:.1f}","min"),
        ("Pollution",f"{p}","index"),
    ]):
        col.markdown(f"""
          <div class="card">
            <h3>{label}</h3>
            <p style="font-size:2rem">{val} <small>{unit}</small></p>
          </div>
        """, unsafe_allow_html=True)

    # Location
    st.markdown("### 📍 Location")
    st.write(ADDRESS)

    # Combined line chart
    melted = df.reset_index().melt(
        id_vars="time", value_vars=["density","speed","pollution"],
        var_name="Metric", value_name="Value"
    )
    chart = alt.Chart(melted).mark_line(point=True).encode(
        x=alt.X("time:N", title="Time", axis=alt.Axis(labelAngle=-45)),
        y=alt.Y("Value:Q", title="Value"),
        color=alt.Color("Metric:N", title="Metric")
    ).properties(title="📊 Traffic & Pollution Trends", width="container")
    st.altair_chart(chart, use_container_width=True)

# --- ADMIN DASHBOARD ---
elif view == "Admin Dashboard":
    st_autorefresh(interval=3000, key="adm")
    d, s, p, eta = simulate_traffic_data()
    now = datetime.now().strftime("%H:%M:%S")
    signal = "🟢 Green" if d < 30 else "🔴 Red"

    st.markdown(f"## Traffic Signal: {signal}")
    st.write(f"- **Density:** {d} veh/min")
    st.write(f"- **Avg. Speed:** {s:.1f} km/h")
    st.write(f"- **ETA:** {eta:.1f} min")

    veh_df = pd.DataFrame([
        {"Vehicle ID": f"V{random.randint(1000,9999)}", "Speed (km/h)": round(random.uniform(40,120),1)}
        for _ in range(8)
    ])
    violations = veh_df[veh_df["Speed (km/h)"] > 80]
    st.markdown("### 🚨 Speed Violations")
    st.dataframe(violations, use_container_width=True)

    st.markdown("### 📍 Location")
    st.write(ADDRESS)

    hist = st.session_state.history.tail(20).reset_index()
    bar = alt.Chart(hist).mark_bar().encode(
        x=alt.X("time:N", title="Time", axis=alt.Axis(labelAngle=-45)),
        y=alt.Y("density:Q", title="Density (veh/min)")
    ).properties(title="📈 Recent Traffic Density", width="container")
    st.altair_chart(bar, use_container_width=True)

    st.text(f"Last updated: {now}")

# --- TRAFFIC & WEATHER PAGE ---
else:
    st_autorefresh(interval=3000, key="tw")
    now = datetime.now().strftime("%H:%M:%S")
    light = random.choice(["🔴 Red","🟡 Yellow","🟢 Green"])
    desc, temp, hum, wind = simulate_weather()

    st.markdown(f"<h2 style='text-align:center'>{light}</h2>", unsafe_allow_html=True)

    st.markdown("### 🌤️ Weather (Fake Data)")
    st.write(f"- **Condition:** {desc}")
    st.write(f"- **Temperature:** {temp:.1f}°C")
    st.write(f"- **Humidity:** {hum}%")
    st.write(f"- **Wind Speed:** {wind:.1f} m/s")

    st.markdown("### 📍 Location")
    st.write(ADDRESS)

    hist2 = st.session_state.history.tail(20).reset_index().melt(
        id_vars="time", value_vars=["density","pollution"],
        var_name="Metric", value_name="Value"
    )
    tw_chart = alt.Chart(hist2).mark_line(point=True).encode(
        x=alt.X("time:N", title="Time", axis=alt.Axis(labelAngle=-45)),
        y=alt.Y("Value:Q", title="Value"),
        color=alt.Color("Metric:N", title="Metric")
    ).properties(title="📈 Traffic & Pollution (Recent)", width="container")
    st.altair_chart(tw_chart, use_container_width=True)

    st.text(f"Last updated: {now}")