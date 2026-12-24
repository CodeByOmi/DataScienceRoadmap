# Final Challenge — Telecom Customer Churn
# Day 1 practical challenge

# Business scenario
# A telecom company wants to identify customers who are likely to leave its service.
# It has collected customer information.

import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Customer_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Monthly_Bill": [500, 800, 1200, 400, 1500, 700, 900, 300, 1100, 600],
    "Tenure_Months": [24, 5, 3, 36, 2, 18, 8, 48, 4, 30],
    "Support_Calls": [1, 5, 7, 0, 8, 2, 4, 0, 6, 1],
    "Churn": [0, 1, 1, 0, 1, 0, 1, 0, 1, 0]
})

print(df.head())

print(df.shape)

print(df.isnull().sum())

print(df["Churn"].value_counts())


def sigmoid(z):
    return 1 / (1 + np.exp(-z))

values = np.array([-3, -1, 0, 1, 3])

result = sigmoid(values)

print(result)

probabilities = np.array([
    0.15, 0.35, 0.48, 0.52, 0.70,
    0.85, 0.95
])

pred_05 = (probabilities >= 0.5).astype(int)
print(pred_05)


pred_07 = (probabilities >= 0.7).astype(int)
print(pred_07)