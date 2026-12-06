
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
file_path = os.path.join(
    BASE_DIR, "dataset", "industrial_security_dataset.csv"
)

df = pd.read_csv(file_path)

print("FIRST FIVE RECORDS")
print(df.head())

print("\nDATASET INFORMATION")
print(df.info())

print("\nSTATISTICAL SUMMARY")
print(df.describe())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

print("\nATTACK TYPE DISTRIBUTION")
print(df["Attack_Type"].value_counts())

print("\nTHREAT LEVEL DISTRIBUTION")
print(df["Threat_Level"].value_counts())

print("\nINDUSTRY TYPE DISTRIBUTION")
print(df["Industry_Type"].value_counts())
