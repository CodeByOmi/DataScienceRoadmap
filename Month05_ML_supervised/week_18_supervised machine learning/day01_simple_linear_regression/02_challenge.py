# Scenario: Employee salary prediction

# A company wants to predict employee salaries based on years of experience.


import pandas as pd

employees = pd.DataFrame({
    "Experience": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Salary": [
        22000, 25000, 28000, 31000, 35000,
        38000, 42000, 45000, 49000, 52000
    ]
})


x = employees[["Experience"]]
y = employees["Salary"]

from sklearn.linear_model import LinearRegression

model = LinearRegression()

model.fit(x,y)

print("slope:", model.coef_)
print("intercept:", model.intercept_)


new_emplyee = pd.DataFrame({
    "Experience" : [6.5,10,15,20,30]
})

pred = model.predict(new_emplyee)
print(pred)