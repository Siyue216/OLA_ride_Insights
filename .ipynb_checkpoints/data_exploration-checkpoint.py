import pandas as pd

# 1. Load the Excel dataset into a pandas "DataFrame" (like a virtual spreadsheet)
print("Loading dataset...")
df = pd.read_excel("OLA_DataSet.xlsx")

# 2. Print the number of rows and columns
print(f"Dataset Shape: {df.shape[0]} rows and {df.shape[1]} columns")

# 3. Print the names of all the columns so we know what data we have
print("\n--- Column Names ---")
print(list(df.columns))

# 4. Show the first 5 rows to see what the actual data looks like
print("\n--- First 5 Rows ---")
print(df.head())
