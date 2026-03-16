import pandas as pd

# Load dataset
file_name = input("Enter CSV file name: ")
df = pd.read_csv(file_name)

print("\n----- DATASET ANALYSIS -----\n")

# Rows and columns
print("Number of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])

# Column names
print("\nColumn Names:")
print(df.columns.tolist())

# Data types
print("\nData Types:")
print(df.dtypes)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Dataset preview
print("\nDataset Preview:")
print(df.head())

print("\nAnalysis Complete!")