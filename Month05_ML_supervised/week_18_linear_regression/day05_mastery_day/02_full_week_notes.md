# Week 18 — Linear Regression

## Simple Linear Regression
- One input feature.
- Equation: `y_pred = b + wX`
- `coef_`: slope; `intercept_`: intercept.

## Multiple Linear Regression
- Two or more input features.
- Equation: `y_pred = b + w1X1 + w2X2 + ...`

## Cost Function
- Residual: `y - y_pred`
- MSE: `mean((y - y_pred)**2)`
- Lower MSE generally means smaller squared errors.

## Gradient Descent
- `y_pred = w*X + b`
- `error = y_pred - y`
- `dw = (2/n) * sum(X * error)`
- `db = (2/n) * sum(error)`
- `w = w - lr * dw`
- `b = b - lr * db`

## Important terms
- Gradient: Cost change direction and rate.
- Learning rate: Update size.
- Iteration: One update.
- Convergence: Cost becomes stable.

## Scikit-learn
- `LinearRegression()`: Create model.
- `fit(X, y)`: Train model.
- `predict(X)`: Predict values.
- `coef_`: Coefficients.
- `intercept_`: Intercept.
- `mean_absolute_error()`: MAE.
- `mean_squared_error()`: MSE.