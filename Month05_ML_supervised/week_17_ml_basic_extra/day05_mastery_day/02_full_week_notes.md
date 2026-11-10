# Week 17 — ML Fundamentals Revision

## 1. Regression Assumptions

- Linearity: Relationship between inputs and target is approximately linear.
- Independence: Errors are independent.
- Homoscedasticity: Error variance remains constant.
- Multicollinearity: Independent variables should not be highly correlated.
- Normality: Residuals are approximately normally distributed.
- Residual = Actual - Predicted.

## 2. Underfitting and Overfitting

- Underfitting: Model is too simple; high training and test error.
- Overfitting: Model memorizes training data; low training error,
  high test error.
- Good fit: Model generalizes well to unseen data.
- Bias: Error from overly simple assumptions.
- Variance: Sensitivity to changes in training data.
- Generalization gap: Difference between training and test performance.

### Mean Squared Error (MSE)

MSE = Average of (Actual - Predicted)^2

Lower MSE generally indicates better predictions.

## 3. Data Leakage

Data leakage occurs when information unavailable at prediction
time enters model training or evaluation.

Types:
- Target leakage: Using information related to the target
  that would not be available at prediction time.
- Train-test contamination: Test information influences training.
- Preprocessing leakage: Preprocessing before splitting data.
- Time leakage: Using future information to predict the past.

Prevention:
- Split data before preprocessing.
- Fit preprocessing only on training data.
- Use Pipeline.
- Remove unavailable future information.

## 4. Cross-Validation

K-Fold Cross-Validation:
1. Divide data into K folds.
2. Train on K-1 folds.
3. Validate on the remaining fold.
4. Repeat K times.
5. Calculate average performance.

Important functions:
- KFold(): Creates folds.
- cross_val_score(): Evaluates models.
- fit(): Trains the model.
- predict(): Generates predictions.

### Negative MSE

scoring="neg_mean_squared_error"

Convert to positive MSE:

mse_scores = -scores

### Model Selection

- Lower mean MSE = Better average performance.
- Lower standard deviation = More consistent performance.
- Compare models using the same folds and metric.
- Never select a model using training error alone.
- Use a separate test set for final evaluation.

## Key Reminder

A good machine learning model should not just
perform well on training data. It should generalize
to unseen data.