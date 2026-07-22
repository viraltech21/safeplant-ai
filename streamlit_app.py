import streamlit as st
import pandas as pd
import plotly.express as px
import json
from pathlib import Path
from streamlit_autorefresh import st_autorefresh

# ----------------------------------
# Page Config
# ----------------------------------

st.set_page_config(
    page_title="SafePlant AI",
    page_icon="🏭",
    layout="wide"
)

st_autorefresh(interval=1000, key="refresh")

# ----------------------------------
# Load Live Stats
# ----------------------------------

BASE_DIR = Path(__file__).resolve().parent
stats_file = BASE_DIR / "stats.json"

if stats_file.exists():
    with open(stats_file, "r") as f:
        stats = json.load(f)
else:
    stats = {
        "workers": 0,
        "helmet_missing": 0,
        "vest_missing": 0,
        "mask_missing": 0,
        "machinery": 0,
        "vehicles": 0,
        "risk_score": 0,
        "status": "LOW"
    }

# ----------------------------------
# Header
# ----------------------------------

st.title("🏭 SafePlant AI")
st.caption("AI Powered Industrial Safety Monitoring Dashboard")

st.divider()

# ----------------------------------
# Metrics
# ----------------------------------

c1, c2, c3, c4 = st.columns(4)

c1.metric("👷 Workers", stats["workers"])
c2.metric("🪖 Helmet Missing", stats["helmet_missing"])
c3.metric("🦺 Vest Missing", stats["vest_missing"])
c4.metric(
    "⚠ Risk Score",
    stats["risk_score"],
    stats["status"]
)

st.divider()

# ----------------------------------
# Main Layout
# ----------------------------------

left, right = st.columns([2.5,1])

# ----------------------------------
# Video
# ----------------------------------

with left:

    st.subheader("📹 Detection Output")

    video = Path("output.mp4")

    if video.exists():
        st.video(str(video))
        st.success("✅ Live detection is active.")
    else:
        st.spinner("🔄 Detector is running... Waiting for first processed frames.")

# ----------------------------------
# Alerts
# ----------------------------------

with right:

    st.subheader("🚨 Live Alerts")

    if stats["helmet_missing"] > 0:
        st.error(
            f"🪖 {stats['helmet_missing']} Worker(s) without Helmet"
        )

    if stats["vest_missing"] > 0:
        st.warning(
            f"🦺 {stats['vest_missing']} Worker(s) without Safety Vest"
        )

    if stats["mask_missing"] > 0:
        st.warning(
            f"😷 {stats['mask_missing']} Worker(s) without Mask"
        )

    if (
        stats["helmet_missing"] == 0
        and
        stats["vest_missing"] == 0
        and
        stats["mask_missing"] == 0
    ):
        st.success("✅ All workers are compliant")

    st.info(f"🚜 Machinery : {stats['machinery']}")
    st.info(f"🚗 Vehicles : {stats['vehicles']}")

st.divider()

# ----------------------------------
# Charts
# ----------------------------------

col1, col2 = st.columns(2)

with col1:

    st.subheader("📈 Current Risk")

    risk = pd.DataFrame({
        "Status":[
            "Risk Score"
        ],
        "Score":[
            stats["risk_score"]
        ]
    })

    fig = px.bar(
        risk,
        x="Status",
        y="Score",
        text="Score",
        range_y=[0,100]
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    st.subheader("🦺 PPE Violations")

    violations = pd.DataFrame({
        "Type":[
            "Helmet",
            "Vest",
            "Mask"
        ],
        "Count":[
            stats["helmet_missing"],
            stats["vest_missing"],
            stats["mask_missing"]
        ]
    })

    fig2 = px.pie(
        violations,
        values="Count",
        names="Type",
        hole=0.5
    )

    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# ----------------------------------
# AI Recommendation
# ----------------------------------

st.subheader("🤖 AI Safety Recommendation")

if stats["status"] == "HIGH":

    st.error("""
### 🔴 HIGH RISK

**Recommended Actions**

- Stop hazardous operations immediately.
- Ensure all workers wear helmets.
- Provide missing safety vests.
- Inspect machinery area.
- Notify the site supervisor.
""")

elif stats["status"] == "MEDIUM":

    st.warning("""
### 🟡 MEDIUM RISK

**Recommended Actions**

- Warn workers.
- Improve PPE compliance.
- Monitor the work area closely.
""")

else:

    st.success("""
### 🟢 LOW RISK

**Recommended Actions**

- PPE compliance is acceptable.
- Continue monitoring.
""")

st.divider()

st.caption("SafePlant AI • Industrial Safety Monitoring System")