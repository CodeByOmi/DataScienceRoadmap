# Week 18 — Day 2: Cost Function & MSE

## 1. Important Terms

- Cost Function: Measures prediction error.
- Residual = Actual − Predicted.
- MSE: Average of squared residuals.

## 2. MSE Formula

MSE = Σ(Actual − Predicted)² / n

- Lower MSE generally means better predictions.
- Squaring prevents negative errors cancelling positive errors.
- Large errors receive higher penalties.

## 3. Python Implementation

```python
from sklearn.metrics import mean_squared_error

residuals = y - predictions

squared_errors = residuals ** 2

mse_manual = squared_errors.mean()

mse = mean_squared_error(y, predictions)
```

## 4. Key Points

- Positive residual: Underprediction.
- Negative residual: Overprediction.
- Cost Function measures model error.
- MSE is one type of Cost Function.
- Goal: Minimize MSE.
- MSE is expressed in squared units.