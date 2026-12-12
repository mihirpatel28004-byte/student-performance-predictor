import pandas as pd

df = pd.read_csv("student-mat.csv", sep=";")

print("Rows and columns:", df.shape)
print(df.head())

print(df.columns.tolist())
print("Missing values:", df.isnull().sum().sum())
print(df["G3"].describe())
print("Students with G3 = 0:", (df["G3"] == 0).sum())

print("--- Link with G3 ---")
print(df.corr(numeric_only=True)["G3"].sort_values(ascending=False))