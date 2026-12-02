import pandas as pd
import numpy as np

df = pd.read_csv("StudentsPerformance.csv")
print("First 5 rows of the dataset:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nNumber of Rows and Columns:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Fill missing numerical values with their median
for column in df.select_dtypes(include=np.number).columns:
    df[column] = df[column].fillna(df[column].median())

# Fill missing categorical values with their mode
for column in df.select_dtypes(include="str").columns:
    if df[column].isnull().any():
        df[column] = df[column].fillna(df[column].mode()[0])

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

score_columns = [
    'math score',
    'reading score',
    'writing score'
]

print("\nStudent Score Statistics:")

statistics = df[score_columns].agg(
    ['mean', 'max', 'min']
)

print(statistics)

print("\nAverage Math Score:")
print(df['math score'].mean())

print("\nAverage Reading Score:")
print(df['reading score'].mean())

print("\nAverage Writing Score:")
print(df['writing score'].mean())

print("\n========== FINAL ANALYSIS ==========")

print("\nTotal Students:", len(df))

print("\nAverage Scores:")
print(df[score_columns].mean())

print("\nMaximum Scores:")
print(df[score_columns].max())

print("\nMinimum Scores:")
print(df[score_columns].min())

df.to_csv("Cleaned_StudentsPerformance.csv", index=False)

print("\nCleaned dataset saved successfully!")