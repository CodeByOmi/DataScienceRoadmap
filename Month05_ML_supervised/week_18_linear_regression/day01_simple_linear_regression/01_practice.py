import pandas as pd

data = pd.DataFrame({
    "Advertising": [1000, 2000, 3000, 4000, 5000],
    "Sales": [20, 35, 50, 65, 80]
})

print(data)
print(data.shape)


x = data[["Advertising"]]
y = data["Sales"]

print(x,y)



from sklearn.linear_model import LinearRegression

model = LinearRegression()

model.fit(x,y)

print("Slope:", model.coef_)
print("Intercept:", model.intercept_)



new_data = pd.DataFrame({
    "Advertising": [2500,4500,6000,7000]
})


pred = model.predict(new_data)
print(pred)

