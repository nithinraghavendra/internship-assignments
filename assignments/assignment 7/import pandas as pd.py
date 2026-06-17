import pandas as pd

# Load dataset
df = pd.read_csv("data.csv")

# 1. Display top rows
print("\n--- Top 5 Rows ---")
print(df.head())

# 2. Find column with highest value (numeric only)
numeric_df = df.select_dtypes(include='number')
max_col = numeric_df.max().idxmax()
max_val = numeric_df.max().max()

print("\nColumn with Highest Value:", max_col)
print("Highest Value:", max_val)

# 3. Count missing values
print("\n--- Missing Values ---")
missing = df.isnull().sum()
print(missing)