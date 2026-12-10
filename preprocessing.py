import pandas as pd

# Load dataset
df = pd.read_csv("dataset/PS_20174392719_1491204439457_log.csv")

# Remove unnecessary columns
df = df.drop(['nameOrig', 'nameDest'], axis=1)

# Convert transaction type into numerical values
df = pd.get_dummies(df, columns=['type'], drop_first=True)

print(df.head())
print(df.shape)

# Separate input features and target
X = df.drop('isFraud', axis=1)
y = df['isFraud']

print("Features shape:", X.shape)
print("Target shape:", y.shape)

from sklearn.model_selection import train_test_split

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("X_train:", X_train.shape)
print("X_test:", X_test.shape)
print("y_train:", y_train.shape)
print("y_test:", y_test.shape)