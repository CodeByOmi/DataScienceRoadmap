import pandas as pd
from sklearn.linear_model import LinearRegression

employees = pd.DataFrame({
    "Experience": [1, 2, 3, 4, 5],
    "Salary": [22000, 25000, 28000, 31000, 35000]
})

X = employees[["Experience"]]
y = employees["Salary"]

model = LinearRegression()
model.fit(X, y)


predictions = model.predict(X)

print(predictions)

residuals = y - predictions

print(residuals)


mse = (residuals ** 2).mean()

print(mse)

from sklearn.metrics import mean_squared_error

mse = mean_squared_error(y, predictions)

print(mse)