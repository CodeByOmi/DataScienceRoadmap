# Multiple Linear Regression

- Uses two or more input features to predict a target.
- Equation: Y = b0 + b1X1 + b2X2 + ... + bnXn
- X = input features; y = target.
- Coefficients show the change in prediction per unit change in a feature, holding other features constant.
- Intercept = predicted output when all features are zero.

## Scikit-learn

from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X, y)
predictions = model.predict(X)

model.intercept_  # Intercept
model.coef_       # Coefficients

## Evaluation

from sklearn.metrics import mean_absolute_error, mean_squared_error

mae = mean_absolute_error(y, predictions)
mse = mean_squared_error(y, predictions)

- MAE = average absolute error.
- MSE = average squared error.
- Lower error generally indicates better predictions.
- Evaluate on unseen data to measure generalization.