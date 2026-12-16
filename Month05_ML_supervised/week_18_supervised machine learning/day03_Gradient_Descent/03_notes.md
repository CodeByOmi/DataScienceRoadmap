# Week 18 — Day 3: Gradient Descent

### 1. Gradient Descent
Optimization algorithm used to minimize a model's cost function by updating parameters.

### 2. Important Terms
- **Gradient:** Direction and rate of cost change.
- **Learning Rate:** Controls parameter update size.
- **Iteration:** One parameter update.
- **Convergence:** Cost becomes stable near a minimum.
- **Optimization:** Finding parameters that minimize cost.

### 3. Update Formula

`New Parameter = Old Parameter - Learning Rate × Gradient`

### 4. Linear Regression

Prediction: `y_pred = w*X + b`

MSE: `mean((y_pred - y)**2)`

Coefficient gradient: `(2/n) * sum(X * error)`

Intercept gradient: `(2/n) * sum(error)`

### 5. Python
- `np.sum()` — Sum array values.
- `len()` — Number of observations.
- `mean_squared_error()` — Calculate MSE.

### 6. Remember
- Small learning rate → slow learning.
- Large learning rate → may overshoot.
- Too few iterations → may not converge.
- Gradient Descent repeatedly updates parameters to reduce cost.