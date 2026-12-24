# Week 19 Day 1 — Classification

## Regression vs Classification
- Regression: predicts numerical values.
- Classification: predicts categories.

## Classification types
- Binary: exactly 2 classes.
- Multiclass: 3 or more classes.

## Logistic Regression
- Supervised classification algorithm.
- Predicts probability between 0 and 1.
- Commonly used for binary classification.

## Sigmoid Function

Formula:

`sigmoid(z) = 1 / (1 + exp(-z))`

```python
import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))
```

## Probability and threshold
- Probability >= threshold: Class 1.
- Probability < threshold: Class 0.
- Default threshold commonly 0.5.

## Important functions
- `np.exp()`: Calculates exponential.
- `np.array()`: Creates NumPy array.
- `df.shape`: Dataset dimensions.
- `df.isnull().sum()`: Missing values.
- `df.nunique()`: Unique values.