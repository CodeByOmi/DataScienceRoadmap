# Scenario: Online store sales prediction
# An online store wants to predict daily sales based on website visitors.


import pandas as pd

store = pd.DataFrame({
    "Visitors": [100, 150, 200, 250, 300, 350, 400, 450],
    "Sales": [20, 28, 35, 45, 52, 60, 68, 75]
})


x = store[["Visitors"]]
y = store["Sales"]

from sklearn.linear_model import LinearRegression

model = LinearRegression()

model.fit(x,y)

predictions = model.predict(x)

residuals = y - predictions

squared_errors = residuals**2

print(residuals)
print(squared_errors)


mse_manual = squared_errors.mean()

print(mse_manual)

from sklearn.metrics import mean_squared_error

mse_sklearn = mean_squared_error(y, predictions)

print(mse_sklearn)