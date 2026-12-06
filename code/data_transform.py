
import pandas as pd
import os
from sklearn.preprocessing import LabelEncoder, MinMaxScaler

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

input_path = os.path.join(
    BASE_DIR, "dataset", "industrial_security_cleaned.csv"
)

output_path = os.path.join(
    BASE_DIR, "dataset", "industrial_security_transformed.csv"
)

df = pd.read_csv(input_path)

# Encode categorical columns
categorical_columns = df.select_dtypes(
    include=["object"]
).columns

for col in categorical_columns:
    encoder = LabelEncoder()
    df[col] = encoder.fit_transform(df[col].astype(str))

# Scale numerical features
numeric_columns = [
    "Network_Traffic_Anomaly",
    "Failed_Login_Attempts",
    "System_Vulnerability_Score",
    "Response_Time_Minutes",
    "System_Availability"
]

scaler = MinMaxScaler()
df[numeric_columns] = scaler.fit_transform(df[numeric_columns])

df.to_csv(output_path, index=False)

print("Data Transformation Completed!")
print(df.head())
print("Saved at:", output_path)
