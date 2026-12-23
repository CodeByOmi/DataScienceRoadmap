# Final Challenge: Employee Salary Prediction
# Imagine an HR analytics company wants to predict employee salaries based on experience, education and working hours


import pandas as pd

df = pd.DataFrame({
    "Experience": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Education": [12, 12, 14, 14, 16, 16, 16, 18, 18, 18],
    "Working_Hours": [40, 42, 40, 45, 42, 40, 45, 42, 40, 45],
    "Salary": [20, 23, 28, 32, 38, 42, 48, 55, 60, 68]
})

x = df[["Experience","Education","Working_Hours"]]
y = df["Salary"]

from sklearn.linear_model import LinearRegression

model=LinearRegression()

model.fit(x,y)

predictions = model.predict(x)

print("intercept: ", model.intercept_)
print("coeff: ", model.coef_)


print("predictiopns:" , predictions)


from sklearn.metrics import mean_squared_error,mean_absolute_error

mae = mean_absolute_error(y, predictions)
mse = mean_squared_error(y, predictions)


print("mae :", mae)
print("mse :", mse)
