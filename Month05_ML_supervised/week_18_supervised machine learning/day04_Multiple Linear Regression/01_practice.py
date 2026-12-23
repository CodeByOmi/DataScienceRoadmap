import pandas as pd

df = pd.DataFrame({
    "Area": [1000, 1200, 1500, 1800, 2000, 2200, 2500, 2800],
    "Bedrooms": [2, 2, 3, 3, 4, 4, 4, 5],
    "Age": [10, 8, 5, 4, 2, 3, 1, 1],
    "Price": [40, 48, 65, 75, 90, 95, 110, 125]
})

X = df[["Area", "Bedrooms", "Age"]]

y = df["Price"]

from sklearn.linear_model import LinearRegression

model = LinearRegression()

model.fit(X,y)

predictions = model.predict(X)
print("predictions :", predictions)

print("intercept:", model.intercept_)
print("coeff :" , model.coef_)


from sklearn.metrics import mean_absolute_error,mean_squared_error

mae = mean_absolute_error(y, predictions)

mse = mean_squared_error(y, predictions)

print("MAE:", mae)
print("MSE:", mse)