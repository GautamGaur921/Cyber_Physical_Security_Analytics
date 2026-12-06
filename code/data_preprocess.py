
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

input_path = os.path.join(
    BASE_DIR, "dataset", "industrial_security_dataset.csv"
)

output_path = os.path.join(
    BASE_DIR, "dataset", "industrial_security_cleaned.csv"
)

df = pd.read_csv(input_path)

# Remove duplicate records
df = df.drop_duplicates()

# Handle missing numerical values
numeric_columns = df.select_dtypes(include=["number"]).columns

for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())

# Handle missing categorical values
categorical_columns = df.select_dtypes(include=["object"]).columns

for col in categorical_columns:
    df[col] = df[col].fillna(df[col].mode()[0])

# Save cleaned data
df.to_csv(output_path, index=False)

print("Data Preprocessing Completed!")
print("Remaining Missing Values:", df.isnull().sum().sum())
print("Cleaned Dataset Shape:", df.shape)
print("Saved at:", output_path)
