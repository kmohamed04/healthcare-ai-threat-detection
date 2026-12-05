import streamlit as st
import pandas as pd
import joblib

# Configure the dashboard
st.set_page_config(
    page_title="Healthcare AI Threat Detection",
    page_icon="🛡️",
    layout="wide"
)

# Load the detection results and trained model
data = pd.read_csv("detection_results.csv")
model = joblib.load("isolation_forest_model.pkl")

# Dashboard title and description
st.title("Healthcare AI Threat Detection")
st.write("Machine learning-based anomaly detection for healthcare access activity.")
st.caption("Demonstration using synthetic healthcare access logs.")

# Calculate summary metrics
total_sessions = len(data)
normal_sessions = (data["predicted_anomaly"] == 0).sum()
anomalous_sessions = (data["predicted_anomaly"] == 1).sum()
anomaly_rate = (anomalous_sessions / total_sessions) * 100

# Display summary metrics
st.subheader("Security Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sessions", total_sessions)
col2.metric("Normal Sessions", normal_sessions)
col3.metric("Suspicious Sessions", anomalous_sessions)
col4.metric("Anomaly Rate", f"{anomaly_rate:.2f}%")

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Calculate model performance
y_true = data["is_anomaly"]
y_pred = data["predicted_anomaly"]

accuracy = accuracy_score(y_true, y_pred)
precision = precision_score(y_true, y_pred)
recall = recall_score(y_true, y_pred)
f1 = f1_score(y_true, y_pred)

# Display model performance
st.subheader("Model Performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Accuracy", f"{accuracy:.2%}")
col2.metric("Precision", f"{precision:.2%}")
col3.metric("Recall", f"{recall:.2%}")
col4.metric("F1-Score", f"{f1:.2f}")

st.caption("Performance measured on synthetic testing data, not real-world healthcare activity.")

# Visualize access activity
st.subheader("Access Activity Analysis")

chart1, chart2 = st.columns(2)

# Display activity distribution
activity_counts = data["predicted_anomaly"].value_counts()
activity_counts = activity_counts.rename({0: "Normal", 1: "Suspicious"})

with chart1:
    st.write("Activity Distribution")
    st.bar_chart(activity_counts)

# Display record access and download behavior
with chart2:
    st.write("Record Access vs. Data Downloads")

    chart_data = data.copy()

    chart_data["Activity Status"] = chart_data[
        "predicted_anomaly"
    ].map({0: "Normal", 1: "Suspicious"})

    st.scatter_chart(
        chart_data,
        x="records_accessed",
        y="download_mb",
        color="Activity Status"
    )

suspicious_data = data[data["predicted_anomaly"] == 1]

# Sort sessions by anomaly score
suspicious_data = suspicious_data.sort_values(
    by="anomaly_score", ascending=False
)

# Add investigation filters
st.sidebar.header("Investigation Filters")

selected_roles = st.sidebar.multiselect(
    "Select Employee Roles",
    options=data["role"].unique(),
    default=data["role"].unique()
)

min_score = st.sidebar.slider(
    "Minimum Anomaly Score",
    min_value=0.0,
    max_value=float(suspicious_data["anomaly_score"].max()),
    value=0.0
)

# Apply filters
filtered_data = suspicious_data[
    (suspicious_data["role"].isin(selected_roles)) &
    (suspicious_data["anomaly_score"] >= min_score)
]

# Display filtered results
st.subheader("Suspicious Activity Investigation")
st.write("Matching sessions:", len(filtered_data))
display_data = filtered_data.drop(
    columns=["is_anomaly", "predicted_anomaly"]
)

display_data = display_data.rename(columns={
    "user_id": "User ID",
    "role": "Employee Role",
    "login_hour": "Login Hour",
    "records_accessed": "Records Accessed",
    "download_mb": "Download (MB)",
    "failed_logins": "Failed Logins",
    "session_duration": "Session Duration (Min)",
    "anomaly_score": "Anomaly Score"
})

st.dataframe(display_data, hide_index=True)

# Manual anomaly detection
st.subheader("Live Anomaly Detection")
st.write("Enter access session details to analyze potential threats.")

login_hour = st.number_input("Login Hour (0-23)", 0, 23, 9)
records = st.number_input("Records Accessed", 0, 1000, 25)
download = st.number_input("Data Downloaded (MB)", 0.0, 1000.0, 10.0)
failed = st.number_input("Failed Login Attempts", 0, 100, 0)
duration = st.number_input("Session Duration (Minutes)", 1, 1440, 60)

if st.button("Analyze Session"):

    session = pd.DataFrame({
        "login_hour": [login_hour],
        "records_accessed": [records],
        "download_mb": [download],
        "failed_logins": [failed],
        "session_duration": [duration]
    })

    prediction = model.predict(session)[0]
    score = -model.decision_function(session)[0]

    if prediction == -1:
        st.error("Suspicious Activity Detected")
    else:
        st.success("Normal Activity Detected")

    st.write(f"Anomaly Score: {score:.4f}")

