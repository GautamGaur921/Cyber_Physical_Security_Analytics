
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

input_path = os.path.join(
    BASE_DIR, "dataset", "industrial_security_cleaned.csv"
)

output_dir = os.path.join(BASE_DIR, "visualizations")
os.makedirs(output_dir, exist_ok=True)

df = pd.read_csv(input_path)

# 1. Threat level distribution
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="Threat_Level")
plt.title("Threat Level Distribution")
plt.savefig(os.path.join(output_dir, "threat_distribution.png"))
plt.close()

# 2. Attack type distribution
plt.figure(figsize=(9, 5))
sns.countplot(data=df, y="Attack_Type")
plt.title("Attack Type Distribution")
plt.savefig(os.path.join(output_dir, "attack_distribution.png"))
plt.close()

# 3. Industry-wise incidents
plt.figure(figsize=(9, 5))
sns.countplot(data=df, y="Industry_Type")
plt.title("Industry-wise Security Incidents")
plt.savefig(os.path.join(output_dir, "industry_incidents.png"))
plt.close()

# 4. Network anomaly vs vulnerability
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="Network_Traffic_Anomaly",
    y="System_Vulnerability_Score",
    hue="Threat_Level"
)
plt.title("Network Anomaly vs System Vulnerability")
plt.savefig(os.path.join(output_dir, "anomaly_vulnerability.png"))
plt.close()

# 5. Correlation heatmap
numeric_df = df.select_dtypes(include=["number"])

plt.figure(figsize=(10, 7))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig(os.path.join(output_dir, "correlation_heatmap.png"))
plt.close()

# 6. Response time distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Response_Time_Minutes"], bins=20, kde=True)
plt.title("Incident Response Time Distribution")
plt.savefig(os.path.join(output_dir, "response_time.png"))
plt.close()

# 7. Physical security breach
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="Physical_Security_Breach")
plt.title("Physical Security Breach Distribution")
plt.savefig(os.path.join(output_dir, "physical_breach.png"))
plt.close()

# 8. System availability
plt.figure(figsize=(8, 5))
sns.histplot(df["System_Availability"], bins=20, kde=True)
plt.title("System Availability Distribution")
plt.savefig(os.path.join(output_dir, "system_availability.png"))
plt.close()

print("All visualizations saved successfully!")
