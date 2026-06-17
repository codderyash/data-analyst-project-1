import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel(r"../data/Power BI Updated Data analyst Data.xlsx")

print("\n===== Dataset Shape =====")
print(df.shape)

print("\n===== Column Names =====")
print(df.columns)

print("\n===== First 5 Rows =====")
print(df.head())

print("\n===== Missing Values =====")
print(df.isnull().sum())

print("\n===== Duplicate Rows =====")
print(df.duplicated().sum())


# Save cleaned data for Power BI

df.to_csv("../outputs/cleaned_student_data.csv", index=False)

print("CSV file saved successfully!")