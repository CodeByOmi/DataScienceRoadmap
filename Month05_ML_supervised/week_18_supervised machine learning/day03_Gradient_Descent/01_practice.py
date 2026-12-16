import pandas as pd



import pandas as pd
from sklearn.metrics import mean_squared_error

df = pd.DataFrame({
    "Advertising": [10, 20, 30, 40],
    "Sales": [30, 50, 70, 90]
})

y = df["Sales"]

df["Prediction_1"] = 10 + df["Advertising"]
df["Prediction_2"] = 10 + 2 * df["Advertising"]

df["Residual_1"] = y - df["Prediction_1"]

mse_1 = mean_squared_error(y, df["Prediction_1"])
mse_2 = mean_squared_error(y, df["Prediction_2"])

print(df)
print("First MSE:", mse_1)
print("Second MSE:", mse_2)


learning_rates = [0.01, 0.1, 0.5, 1.0]

w = 10
gradient = 4

for lr in learning_rates:

    new_w = w - lr * gradient

    print(lr, new_w)



import numpy as np
import pandas as pd

df = pd.DataFrame({
    "Advertising": [1, 2, 3, 4, 5],
    "Sales": [3, 5, 7, 9, 11]
})


X = df["Advertising"].values
y = df["Sales"].values

w = 0
b = 0

learning_rate = 0.01
iterations = 1000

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