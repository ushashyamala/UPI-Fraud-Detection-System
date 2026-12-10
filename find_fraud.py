import pandas as pd

# Dataset path
file_path = "dataset/PS_20174392719_1491204439457_log.csv"

# Load dataset
df = pd.read_csv(file_path)

# Select fraud transactions
fraud_transactions = df[df["isFraud"] == 1]

# Display first fraud transaction
print("First Fraud Transaction:")
print(fraud_transactions.head(1).T)