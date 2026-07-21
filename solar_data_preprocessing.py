# -*- coding: utf-8 -*-
"""
Created on Thu Aug 28 22:00:39 2025

@author: tejaj
"""
import pandas as pd

import numpy as np
import matplotlib.pyplot as plt
pr = pd.read_excel(r"C:\Users\tejaj\Downloads\Dataset_253 (1)\Dataset_253\WMS Report.xlsx")
print(pr.isnull().sum())

pr.isna().sum()

pr.head()
pr.tail()
pr.shape

pr.info()

pr.duplicated().sum()

#garbage value

for i in pr.select_dtypes(include = "object".columns):
    print(pr(i).value_counts)
    print("***"*10)
    
for col in pr.select_dtypes(include=["object"]).columns:
    print(f"Value counts for {col}:")
    print(pr[col].value_counts())
    print("***" * 10)


pr.describe()

pr.describe().T

import seaborn as sns

pr.corr()

print(pr.dtypes)

#outliers


def detect_outliers_iqr(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5*IQR
    upper = Q3 + 1.5*IQR
    outliers = df[(df[column] < lower) | (df[column] > upper)]
    return outliers

# Apply to all numeric columns
for col in pr.select_dtypes(include=[np.number]).columns:
    outliers = detect_outliers_iqr(pr, col)
    print(f"{col}: {len(outliers)} outliers")

# Boxplot for all numeric columns
plt.figure(figsize=(12,6))
sns.boxplot(data=pr.select_dtypes(include=[np.number]))
plt.xticks(rotation=90)
plt.show()


#normalization
from sklearn.preprocessing import StandardScaler, MinMaxScaler

scaler = StandardScaler()
pr_scaled = pr.copy()
pr_scaled[pr.select_dtypes(include=[np.number]).columns] = scaler.fit_transform(
    pr.select_dtypes(include=[np.number])
)



print(pr_scaled.head())
print(pr_scaled.describe())


pr.to_excel(r"C:\Users\tejaj\Downloads\Dataset_253 (1)\Dataset_253\WMS_Report_Cleaned.xlsx", index=False)


pr.hist()
plt.hist(pr["GII "])

# Date parts

print(pr.columns)


































