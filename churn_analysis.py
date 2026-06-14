import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")

print("========== DATASET OVERVIEW ==========")
print(df.shape)
print(df.head())

# Check Missing Values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

# Fill missing TotalCharges
df["TotalCharges"] = df["TotalCharges"].fillna(df["TotalCharges"].median())

# Churn Distribution
churn_counts = df["Churn"].value_counts()

plt.figure(figsize=(6,4))
churn_counts.plot(kind="bar")
plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")
plt.savefig("Churn_Distribution.png")
plt.close()

# Contract vs Churn
contract_churn = pd.crosstab(df["Contract"], df["Churn"])

contract_churn.plot(kind="bar", figsize=(8,5))
plt.title("Contract Type vs Churn")
plt.ylabel("Count")
plt.savefig("Contract_vs_Churn.png")
plt.close()

# Tenure Distribution by Churn
plt.figure(figsize=(6,4))
df[df["Churn"]=="Yes"]["tenure"].hist(alpha=0.7, label="Churned")
df[df["Churn"]=="No"]["tenure"].hist(alpha=0.7, label="Stayed")
plt.legend()
plt.title("Tenure vs Churn")
plt.xlabel("Tenure")
plt.ylabel("Customers")
plt.savefig("Tenure_vs_Churn.png")
plt.close()

# Monthly Charges vs Churn
plt.figure(figsize=(6,4))
df.boxplot(column="MonthlyCharges", by="Churn")
plt.title("Monthly Charges vs Churn")
plt.suptitle("")
plt.savefig("MonthlyCharges_vs_Churn.png")
plt.close()

# Churn Percentage
churn_rate = (df["Churn"] == "Yes").mean() * 100

print("\n========== ANALYSIS RESULTS ==========")
print(f"Overall Churn Rate: {churn_rate:.2f}%")

print("\nContract Type Distribution:")
print(pd.crosstab(df["Contract"], df["Churn"]))

# Save cleaned dataset
df.to_csv("Cleaned_Churn_Data.csv", index=False)

print("\nAnalysis Completed Successfully!")
print("Charts Generated:")
print("- Churn_Distribution.png")
print("- Contract_vs_Churn.png")
print("- Tenure_vs_Churn.png")
print("- MonthlyCharges_vs_Churn.png")