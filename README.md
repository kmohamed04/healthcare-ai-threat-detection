# Healthcare AI Threat Detection

## Project Overview

This project explores the use of artificial intelligence and machine learning in healthcare cybersecurity. It uses an Isolation Forest model to identify unusual access activity, including excessive record access, large data downloads, and repeated failed login attempts.

An interactive Streamlit dashboard allows security analysts to visualize access activity, investigate suspicious sessions, and analyze new access behavior.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Isolation Forest
- Streamlit
- Joblib
- Git and GitHub

## Project Objectives

- Generate and analyze synthetic healthcare access logs.
- Identify anomalous behavior using unsupervised machine learning.
- Evaluate model performance using classification metrics.
- Develop an interactive security monitoring dashboard.
- Simulate suspicious access activity for security investigations.

## Dataset

The dataset contains 5,000 synthetic healthcare access sessions:

- 4,750 normal sessions (95%)
- 250 anomalous sessions (5%)

| Feature | Description |
|---|---|
| user_id | Simulated employee identifier |
| role | Doctor, Nurse, or Admin |
| login_hour | Hour of access |
| records_accessed | Number of records accessed |
| download_mb | Amount of data downloaded |
| failed_logins | Number of failed login attempts |
| session_duration | Session duration in minutes |
| is_anomaly | Known synthetic activity classification |

No real patient information or protected health information (PHI) was used.

## Machine Learning Model

The project uses Isolation Forest, an unsupervised machine learning algorithm that identifies unusual behavior by isolating observations that differ from typical activity.

The model analyzes five behavioral features:

- Login hour
- Records accessed
- Data downloaded
- Failed login attempts
- Session duration

The dataset was divided into 80% training data and 20% testing data. The model was trained without using the anomaly labels.

## Model Performance

The model was evaluated using 1,000 synthetic testing sessions.

| Metric | Result |
|---|---|
| Accuracy | 100% |
| Precision | 100% |
| Recall | 100% |
| F1-Score | 1.00 |
| False Positives | 0 |
| False Negatives | 0 |

![Model Evaluation](screenshots/model_evaluation.png)

These results reflect the clear separation between normal and anomalous behavior in the synthetic dataset. They do not represent expected performance in a real healthcare environment.

## Security Dashboard

### Dashboard Overview

![Dashboard Overview](screenshots/dashboard_overview.png)

Displays access session statistics, model performance metrics, and activity visualizations.

### Suspicious Activity Investigation

![Suspicious Activity Investigation](screenshots/suspicious_activity_investigation.png)

Allows analysts to investigate flagged sessions using employee role filters and anomaly scores.

### Normal Activity Detection

![Normal Activity Detection](screenshots/normal_activity_detection.png)

The model classified a simulated normal access session with an anomaly score of -0.1148.

### Suspicious Activity Detection

![Suspicious Activity Detection](screenshots/suspicious_activity_detection.png)

The model flagged a simulated suspicious access session with an anomaly score of 0.1829.

## Project Structure

| File | Purpose |
|---|---|
| generate_data.py | Generates synthetic healthcare access logs |
| analyze_data.py | Performs exploratory data analysis |
| train_model.py | Trains and evaluates the Isolation Forest model |
| app.py | Runs the interactive Streamlit dashboard |
| healthcare_access_logs.csv | Generated synthetic dataset |
| detection_results.csv | Model predictions and anomaly scores |
| isolation_forest_model.pkl | Saved machine learning model |
| requirements.txt | Project dependencies |
| screenshots/ | Project documentation screenshots |

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/kmohamed04/healthcare-ai-threat-detection.git
cd healthcare-ai-threat-detection
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Generate and analyze the dataset:

```bash
python generate_data.py
python analyze_data.py
```

Train and evaluate the model:

```bash
python train_model.py
```

Launch the dashboard:

```bash
python -m streamlit run app.py
```

## Key Takeaways

- Applying machine learning to cybersecurity anomaly detection.
- Generating, processing, and analyzing structured datasets.
- Training and evaluating an unsupervised machine learning model.
- Understanding classification metrics and anomaly scores.
- Developing interactive dashboards for security investigations.

## Limitations and Future Improvements

- The model was trained exclusively on synthetic data.
- Unusual behavior does not necessarily indicate malicious activity.
- The model does not account for individual employee behavior patterns.
- The dashboard is a local simulation rather than a live monitoring system.

Future improvements could include real-time log ingestion, employee-specific behavioral baselines, SIEM integration, and cloud deployment.

## Disclaimer

This project was developed for educational and research purposes. It is not intended for production healthcare environments.

## License

This project is licensed under the MIT License.
