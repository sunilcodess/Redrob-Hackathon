import pandas as pd

df = pd.read_csv("submission.csv")

print("TOTAL ROWS:")
print(len(df))

print("\nFIRST 5 ROWS:")
print(df.head())

print("\nLAST 5 ROWS:")
print(df.tail())