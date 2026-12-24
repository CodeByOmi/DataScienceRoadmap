# Business scenario: Manufacturing production cost prediction

# A manufacturing company wants to predict its daily production cost based on:
# - Machine operating hours
# - Number of workers
# - Raw material consumed

# The company has collected this historical data.


import pandas as pd

df = pd.DataFrame({
    "Machine_Hours": [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
    "Workers": [3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8],
    "Raw_Material": [10, 12, 15, 17, 20, 22, 25, 27, 30, 32, 35, 37],
    "Production_Cost": [500, 580, 700, 780, 900, 980, 1100, 1180, 1300, 1380, 1500, 1580]
})


# Task A — Data inspection

print(df.head())
print(df.shape)
print(df.isna().sum().sum())

print(df.info())
print(df.describe())

x = df[["Machine_Hours","Workers","Raw_Material"]]
y = df["Production_Cost"]




# Task B — Simple Linear Regression

x_simple = df[["Machine_Hours"]]

from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(x_simple,y)

print("intercept:", model.intercept_)
print("coefficiant:", model.coef_)

predictions_simp = model.predict(x_simple)
print("predictions: ", predictions_simp)


from sklearn.metrics import mean_squared_error,mean_absolute_error

mae = mean_absolute_error(y,predictions_simp)
print("mae :",mae)

mse = mean_squared_error(y,predictions_simp)
print("mse: ",mse)




# Task C — Multiple Linear Regression


model = LinearRegression()
model.fit(x,y)

print("intercept:", model.intercept_)
print("coefficiant:", model.coef_)

predictions_multi = model.predict(x)
print("predictions: ", predictions_multi)


from sklearn.metrics import mean_squared_error,mean_absolute_error

mae = mean_absolute_error(y,predictions_multi)
print("mae :",mae)

mse = mean_squared_error(y,predictions_multi)
print("mse: ",mse)






# Task D — Compare models

comparison = pd.DataFrame({
    "Model": [
        "Simple Linear Regression",
        "Multiple Linear Regression"
    ],
    "MAE": [
        mean_absolute_error(y, predictions_simp),
        mean_absolute_error(y, predictions_multi)
    ],
    "MSE": [
        mean_squared_error(y, predictions_simp),
        mean_squared_error(y, predictions_multi)
    ]
})

print(comparison)





# Task E — Manual Gradient Descent

import numpy as np

X = np.array([1, 2, 3, 4, 5])
y = np.array([3, 5, 7, 9, 11])

w = 0
b = 0

learning_rate = 0.01
iterations = 1000
n = len(X)

for i in range(iterations):

    # Step 1: Calculate predictions
    y_pred = w * X + b

    # Step 2: Calculate errors
    error = y_pred - y

    # Step 3: Calculate gradients
    dw = (2/n) * np.sum(X * error)
    db = (2/n) * np.sum(error)

    # Step 4: Update parameters
    w = w - learning_rate * dw
    b = b - learning_rate * db

# Final predictions
y_pred = w * X + b

# Calculate MSE
mse = np.mean((y - y_pred)**2)

print("Final w:", w)
print("Final b:", b)
print("Final MSE:", mse)

# Predict for X = 6
prediction = w * 6 + b

print("Prediction for X=6:", prediction)

