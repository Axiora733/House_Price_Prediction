
import pandas as pd

# Load the original dataset
df = pd.read_csv("dataset/tamilnadu_data.csv")

# Remove columns that are completely empty
df = df.dropna(axis=1, how="all")

# Remove duplicate records
df = df.drop_duplicates()

# Save the cleaned dataset
df.to_csv("dataset/tamilnadu_cleaned.csv", index=False)

print("Dataset cleaning completed!")
print("Total records:", len(df))
print("Columns:", list(df.columns))
