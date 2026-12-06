
import pandas as pd
import os
from scipy.stats import chi2_contingency, f_oneway

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

file_path = os.path.join(
    BASE_DIR, "dataset", "industrial_security_cleaned.csv"
)

df = pd.read_csv(file_path)

# Chi-square test: Attack type vs threat level
print("--- CHI-SQUARE TEST ---")

table = pd.crosstab(
    df["Attack_Type"],
    df["Threat_Level"]
)

chi2, p_value, dof, expected = chi2_contingency(table)

print("Chi-square Statistic:", round(chi2, 4))
print("P-value:", round(p_value, 4))

if p_value < 0.05:
    print("Significant association found.")
else:
    print("No significant association found.")

# One-way ANOVA: Response time across threat levels
print("\n--- ONE-WAY ANOVA ---")

groups = [
    df[df["Threat_Level"] == level]["Response_Time_Minutes"]
    for level in ["Low", "Medium", "High"]
]

f_stat, anova_p = f_oneway(*groups)

print("F-Statistic:", round(f_stat, 4))
print("P-value:", round(anova_p, 4))

if anova_p < 0.05:
    print("Significant difference found.")
else:
    print("No significant difference found.")
