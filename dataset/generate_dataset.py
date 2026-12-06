
import pandas as pd
import numpy as np
import os

# Reproducibility
np.random.seed(12413025)

# Number of simulated industrial security incidents
n = 1000

# Generate synthetic dataset
data = {
    "Incident_ID": range(1, n + 1),

    "Industry_Type": np.random.choice(
        ["Power Plant", "Oil and Gas", "Water Treatment",
         "Manufacturing", "Transportation"], n
    ),

    "Attack_Type": np.random.choice(
        ["Malware", "Phishing", "Unauthorized Access",
         "DDoS", "Equipment Tampering"], n
    ),

    "Network_Traffic_Anomaly": np.random.randint(0, 101, n),

    "Failed_Login_Attempts": np.random.poisson(5, n),

    "System_Vulnerability_Score": np.random.randint(1, 101, n),

    "Physical_Security_Breach": np.random.choice(
        [0, 1], n, p=[0.75, 0.25]
    ),

    "Response_Time_Minutes": np.random.uniform(1, 60, n),

    "System_Availability": np.random.uniform(60, 100, n),

    "Security_Patch_Status": np.random.choice(
        ["Updated", "Outdated", "Critical"], n
    ),

    "Incident_Status": np.random.choice(
        ["Resolved", "Under Investigation", "Open"], n
    )
}

df = pd.DataFrame(data)

# Calculate simulated risk score
risk_score = (
    0.25 * (df["Network_Traffic_Anomaly"] / 100) +
    0.20 * (df["Failed_Login_Attempts"] / 15) +
    0.25 * (df["System_Vulnerability_Score"] / 100) +
    0.15 * df["Physical_Security_Breach"] +
    0.15 * (df["Response_Time_Minutes"] / 60)
)

# Generate three risk categories
df["Threat_Level"] = pd.qcut(
    risk_score,
    q=3,
    labels=["Low", "Medium", "High"]
)

# Save dataset
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
output_path = os.path.join(BASE_DIR, "industrial_security_dataset.csv")

df.to_csv(output_path, index=False)

print("Industrial Security Dataset Generated Successfully!")
print("Total Records:", len(df))
print("Dataset Shape:", df.shape)
print("\nThreat Level Distribution:")
print(df["Threat_Level"].value_counts())
print("\nSaved at:", output_path)
