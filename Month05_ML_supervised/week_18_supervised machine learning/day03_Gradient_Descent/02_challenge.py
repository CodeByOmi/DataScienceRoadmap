# A logistics company wants to predict delivery costs based on the distance travelled.

import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Distance_km": [5, 10, 15, 20, 25, 30, 35, 40],
    "Delivery_Cost": [40, 65, 90, 115, 140, 165, 190, 215]
})

X = df["Distance_km"].values
y = df["Delivery_Cost"].values

w = 0
b = 0

learning_rate = 0.001
iterations = 20000

n = len(X)

for i in range(iterations):

    y_pred = w * X + b

    error = y_pred - y

    dw = (2/n) * np.sum(X * error)

    db = (2/n) * np.sum(error)

    w = w - learning_rate * dw

    b = b - learning_rate * db

print("Coefficient:", w)
print("Intercept:", b)

from sklearn.metrics import mean_squared_error

y_pred = w * X + b

mse = mean_squared_error(y, y_pred)

print("Final MSE:", mse)

results = pd.DataFrame({
    "Actual": y,
    "Predicted": y_pred
})

print(results)


distance = 50

predicted_cost = w * distance + b

print("Predicted delivery cost:", predicted_cost)