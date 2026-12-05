import pandas as pd

# Load the healthcare access logs
data = pd.read_csv("healthcare_access_logs.csv")

# Display the first five rows
print(data.head())

# Display dataset dimensions
print("\nDataset dimensions:")
print(data.shape)

# Display dataset information
print("\nDataset information:")
data.info()

# Check for missing values
print("\nMissing values:")
print(data.isnull().sum())

# Display statistical summary
print("\nStatistical summary:")
print(data.describe())

# Count normal and anomalous sessions
print("\nActivity distribution:")
print(data["is_anomaly"].value_counts())

# Calculate percentages
print("\nActivity percentages:")
print(data["is_anomaly"].value_counts(normalize=True) * 100)

# Compare average behavior by anomaly label
print("\nNormal vs. anomalous behavior:")
print(data.groupby("is_anomaly")[
    ["records_accessed", "download_mb", "failed_logins", "session_duration"]
].mean().round(2))

