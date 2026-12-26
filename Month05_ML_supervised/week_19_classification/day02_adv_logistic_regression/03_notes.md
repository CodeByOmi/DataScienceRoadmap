# Week 19 — Day 2: Logistic Regression

- `train_test_split()` → divides data into training and testing sets.
- `test_size=0.2` → 80% training, 20% testing.
- `stratify=y` → preserves class proportions.
- `random_state=42` → reproducible split.
- `StandardScaler()` → standardizes features.
- `fit_transform()` → learns and transforms training data.
- `transform()` → transforms test data using learned statistics.
- `model.fit(X, y)` → trains model.
- `model.predict(X)` → predicts classes.
- `model.predict_proba(X)` → predicts class probabilities.
- `[:, 1]` → extracts positive-class probability.
- Default binary threshold → 0.5.
- Lower threshold → generally more positive predictions.
- Higher threshold → generally fewer positive predictions.
- Avoid data leakage: split first, fit preprocessing on training data only.

**Remember:** Probabilities are estimates, not guarantees. Choose thresholds according to business costs and objectives.