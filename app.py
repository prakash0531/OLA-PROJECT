# =========================================================
# OLA | Enterprise Mobility Intelligence Platform (V4)
# Author: Prakash Chowdhary
# Level: PRODUCT COMPANY / CONSULTING GRADE
# =========================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ---------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------
st.set_page_config(
    page_title="OLA | Enterprise Mobility Intelligence",
    page_icon="🚖",
    layout="wide"
)

# ---------------------------------------------------------
# THEME
# ---------------------------------------------------------
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top left, #0f172a, #020617);
}
.kpi {
    background: linear-gradient(135deg, #1e293b, #020617);
    padding: 18px;
    border-radius: 16px;
    box-shadow: 0 0 25px rgba(56,189,248,0.15);
}
.kpi-title { color: #94a3b8; font-size: 13px; }
.kpi-value { font-size: 28px; font-weight: 800; color: #e5e7eb; }
.insight {
    background: #020617;
    border-left: 5px solid #38bdf8;
    padding: 14px;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# LOAD DATA (AUTO SAFE)
# ---------------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("/Users/prakashchoudhary/Desktop/ola_july_rides.csv")
    df.columns = df.columns.str.lower().str.replace(" ", "_")

    date_candidates = [
        'date', 'ride_date', 'pickup_datetime',
        'booking_time', 'request_time', 'pickup_time'
    ]

    date_col = next((c for c in date_candidates if c in df.columns), None)

    if date_col is None:
        st.error("❌ No date column found")
        st.write(df.columns.tolist())
        st.stop()

    df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
    df = df.dropna(subset=[date_col])

    df['date'] = df[date_col].dt.date
    df['hour'] = df[date_col].dt.hour
    df['day'] = df[date_col].dt.day_name()
    df['week_type'] = np.where(df['day'].isin(['Saturday','Sunday']), 'Weekend', 'Weekday')

    return df

df = load_data()

# ---------------------------------------------------------
# SIDEBAR CONTROLS
# ---------------------------------------------------------
st.sidebar.title("🎛️ Command Center")

search = st.sidebar.text_input("🔍 Smart Search")

if search:
    df = df[df.apply(lambda r: r.astype(str).str.contains(search, case=False).any(), axis=1)]

city = st.sidebar.multiselect(
    "City", df['pickup_location'].unique() if 'pickup_location' in df else []
)
vehicle = st.sidebar.multiselect(
    "Vehicle", df['vehicle_type'].unique() if 'vehicle_type' in df else []
)

filtered = df.copy()
if city:
    filtered = filtered[filtered['pickup_location'].isin(city)]
if vehicle:
    filtered = filtered[filtered['vehicle_type'].isin(vehicle)]

completed = filtered[filtered['ride_status']=='Completed'] if 'ride_status' in df else filtered
cancelled = filtered[filtered['ride_status']!='Completed'] if 'ride_status' in df else filtered

# ---------------------------------------------------------
# HEADER
# ---------------------------------------------------------
st.title("🚖 OLA Mobility Intelligence Platform")
st.caption("Demand • Revenue • Operations • Insights")

# ---------------------------------------------------------
# KPI STRIP
# ---------------------------------------------------------
c1,c2,c3,c4,c5 = st.columns(5)

def kpi(col,title,val):
    col.markdown(f"""
    <div class="kpi">
        <div class="kpi-title">{title}</div>
        <div class="kpi-value">{val}</div>
    </div>
    """, unsafe_allow_html=True)

kpi(c1,"Total Rides",f"{len(filtered):,}")
kpi(c2,"Completed",f"{len(completed):,}")
kpi(c3,"Cancelled",f"{len(cancelled):,}")
kpi(c4,"Completion %",
    f"{round(len(completed)/len(filtered)*100,2) if len(filtered)>0 else 0}%")
kpi(c5,"Avg Fare ₹",
    f"{round(completed['fare_amount'].mean(),2) if 'fare_amount' in df else 'NA'}")

# ---------------------------------------------------------
# MOVING AVERAGE TREND
# ---------------------------------------------------------
st.subheader("📈 Demand Trend (Moving Average)")

daily = filtered.groupby('date').size().reset_index(name='rides')
daily['7d_avg'] = daily['rides'].rolling(7).mean()

fig = px.line(daily, x='date', y=['rides','7d_avg'])
st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------------
# TOP PERFORMERS
# ---------------------------------------------------------
st.subheader("🏆 Top Performers")

c1,c2 = st.columns(2)

with c1:
    if 'pickup_location' in df:
        top_city = completed.groupby('pickup_location').size().sort_values(ascending=False).head(5)
        st.bar_chart(top_city)

with c2:
    if 'vehicle_type' in df and 'fare_amount' in df:
        top_vehicle = completed.groupby('vehicle_type')['fare_amount'].sum().sort_values(ascending=False).head(5)
        st.bar_chart(top_vehicle)

# ---------------------------------------------------------
# DATA HEALTH MONITOR
# ---------------------------------------------------------
st.subheader("🧪 Data Health Monitor")

health = {
    "Rows": len(df),
    "Missing Values": int(df.isnull().sum().sum()),
    "Cancellation Rate %": round(len(cancelled)/len(filtered)*100,2)
}

st.json(health)

# ---------------------------------------------------------
# AUTO INSIGHTS
# ---------------------------------------------------------
st.subheader("🧠 Auto Insights")

if len(daily) > 7:
    trend = "increasing 📈" if daily['rides'].iloc[-1] > daily['7d_avg'].iloc[-1] else "declining 📉"
    st.markdown(f"""
    <div class="insight">
    • Demand trend is <b>{trend}</b><br>
    • Peak hour: <b>{filtered.groupby('hour').size().idxmax()}</b><br>
    • Most used vehicle: <b>{completed['vehicle_type'].mode()[0]}</b>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# EXPORT DATA
# ---------------------------------------------------------
st.subheader("📥 Export")

csv = filtered.to_csv(index=False).encode()
st.download_button(
    "Download Filtered Data",
    csv,
    "ola_filtered_data.csv",
    "text/csv"
)

# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------
st.markdown("---")
st.caption("© 2026 OLA Enterprise Analytics | Built by Prakash Chowdhary")


