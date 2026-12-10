import pandas as pd

# Dataset path
file_path = "dataset/PS_20174392719_1491204439457_log.csv"

# Load dataset
df = pd.read_csv(file_path)

# Display first 5 rows
print("First 5 rows:")
print(df.head())

# Display dataset shape
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns)

# Display data types
print("\nData Types:")
print(df.dtypes)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check fraud distribution
print("\nFraud Distribution:")
print(df['isFraud'].value_counts())