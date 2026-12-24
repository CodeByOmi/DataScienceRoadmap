# Week 18 — Day 1: Simple Linear Regression

## 1. Definition
- Supervised ML algorithm.
- Predicts continuous numerical values.
- Simple Linear Regression uses one input feature.

## 2. Equation

ŷ = β₀ + β₁X

- X: Input feature
- ŷ: Predicted value
- β₀: Intercept
- β₁: Slope

## 3. Important Terms
- Feature (X): Input.
- Target (y): Value to predict.
- Residual: Actual − Predicted.
- Slope: Change in prediction for one-unit increase in X.

## 4. Scikit-learn

```python
from sklearn.linear_model import LinearRegression

X = data[["Advertising"]]
y = data["Sales"]

model = LinearRegression()
model.fit(X, y)

model.coef_       # Slope
model.intercept_  # Intercept

model.predict(X)
```

## 5. Key Functions
- `fit()` — Train model.
- `predict()` — Make predictions.
- `coef_` — Learned slope.
- `intercept_` — Learned intercept.

**Goal:** Learn the relationship between one input and a numerical target to predict new values.