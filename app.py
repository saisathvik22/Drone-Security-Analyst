
import streamlit as st
import pandas as pd

from src.detection import detect_objects
from src.alerts import generate_alert
from src.database import create_table, save_event, get_events, clear_events
from src.telementry import process_telemetry

st.set_page_config(page_title="Drone Security Analyst", page_icon="🚁")

st.title("Drone Security Analyst Agent")
st.write("Drone Security Monitoring Dashboard")

create_table()

data = pd.read_csv("data/sample_frames.csv")

st.subheader("Drone Frame Information")
st.dataframe(data)

if st.button("Process Drone Frames"):
    clear_events()

    for _, row in data.iterrows():
        telemetry = process_telemetry(row)
        objects = detect_objects(row["description"])
        alerts = generate_alert(row["time"], row["description"])

        for obj in objects:
            save_event(
                int(row["frame_id"]),
                telemetry["time"],
                telemetry["location"],
                obj,
                row["description"],
                "; ".join(alerts)
            )

    st.success("Drone frames processed successfully!")

events = get_events()

columns = [
    "id", "frame_id", "time", "location",
    "object", "description", "alert"
]

df = pd.DataFrame(events, columns=columns)

st.subheader("Security Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric("Total Frames", len(data))
col2.metric("Detected Events", len(df))
col3.metric(
    "Security Alerts",
    len(df[df["alert"] != ""]) if not df.empty else 0
)

st.subheader("Detected Events")

if not df.empty:
    st.dataframe(df)
else:
    st.info("Click Process Drone Frames.")

st.subheader("Search Events")

search = st.text_input("Search by truck, person, or location")

if search and not df.empty:
    results = df[
        df.astype(str).apply(
            lambda row: row.str.contains(
                search, case=False, na=False
            ).any(),
            axis=1
        )
    ]
    st.dataframe(results)

st.subheader("Security Assistant")

question = st.text_input("Ask about security events")

if question:
    q = question.lower()

    if "truck" in q:
        answer = df[df["object"] == "Truck"]
    elif "person" in q:
        answer = df[df["object"] == "Person"]
    elif "alert" in q or "midnight" in q:
        answer = df[df["alert"] != ""]
    else:
        answer = pd.DataFrame()

    if not answer.empty:
        st.dataframe(answer)
    else:
        st.info("No matching events found.")
