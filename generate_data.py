import pandas as pd
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

# Define the number of access sessions
num_normal = 4750
num_anomalous = 250

# Generate normal employee activity
normal_data = pd.DataFrame({
    "user_id": np.random.randint(1000, 1200, num_normal),
    "role": np.random.choice(["Doctor", "Nurse", "Admin"], num_normal),
    "login_hour": np.random.randint(7, 19, num_normal),
    "records_accessed": np.random.randint(1, 50, num_normal),
    "download_mb": np.random.uniform(0.1, 20, num_normal).round(2),
    "failed_logins": np.random.randint(0, 3, num_normal),
    "session_duration": np.random.randint(10, 120, num_normal),
    "is_anomaly": 0
})

# Generate anomalous employee activity
anomalous_data = pd.DataFrame({
    "user_id": np.random.randint(1000, 1200, num_anomalous),
    "role": np.random.choice(["Doctor", "Nurse", "Admin"], num_anomalous),
    "login_hour": np.random.choice([0, 1, 2, 3, 4, 5, 22, 23], num_anomalous),
    "records_accessed": np.random.randint(100, 1000, num_anomalous),
    "download_mb": np.random.uniform(50, 500, num_anomalous).round(2),
    "failed_logins": np.random.randint(5, 20, num_anomalous),
    "session_duration": np.random.randint(120, 360, num_anomalous),
    "is_anomaly": 1
})

# Combine normal and anomalous activity
data = pd.concat([normal_data, anomalous_data], ignore_index=True)

# Shuffle the dataset
data = data.sample(frac=1, random_state=42).reset_index(drop=True)

# Export the dataset to a CSV file
data.to_csv("healthcare_access_logs.csv", index=False)

# Display dataset information
print("Dataset generated successfully!")
print("Total access sessions:", len(data))
print(data.head())