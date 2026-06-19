import pandas as pd

df = pd.read_excel("finaldata2.xlsx")
print("Columns:")
print(df.columns.tolist())
print("\nShape:", df.shape)
print("\nFirst few rows:")
print(df.head())
