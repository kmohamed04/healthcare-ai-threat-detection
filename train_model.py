import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split

# Load the dataset
data = pd.read_csv("healthcare_access_logs.csv")

# Select features for anomaly detection
features = [
    "login_hour",
    "records_accessed",
    "download_mb",
    "failed_logins",
    "session_duration"
]

X = data[features]
y = data["is_anomaly"]

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Initialize the Isolation Forest model
model = IsolationForest(
    n_estimators=100,
    contamination=0.05,
    random_state=42
)

# Train the Isolation Forest model
model.fit(X_train)

print("Model training completed successfully!")

# Make predictions on the testing data
predictions = model.predict(X_test)

# Convert predictions to match our dataset labels
y_pred = [1 if prediction == -1 else 0 for prediction in predictions]

from sklearn.metrics import classification_report, confusion_matrix

# Evaluate model performance
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

import joblib

# Save the trained model
joblib.dump(model, "isolation_forest_model.pkl")

print("\nModel saved successfully!")

# Create a DataFrame containing the testing sessions
results = data.loc[X_test.index].copy()

# Add model predictions and anomaly scores
results["predicted_anomaly"] = y_pred
results["anomaly_score"] = -model.decision_function(X_test)

# Export the results
results.to_csv("detection_results.csv", index=False)

print("Detection results saved successfully!")

