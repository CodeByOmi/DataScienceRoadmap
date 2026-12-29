
# Week 19 — Classification

## 1. Logistic Regression
- Supervised ML algorithm used for classification.
- Predicts the probability of class 0 or class 1.
- Commonly used for binary classification.

## 2. Train-Test Split & Scaling
- `train_test_split()` divides data into training and testing sets.
- `stratify=y` maintains class proportions.
- `StandardScaler()` standardizes numerical features.
- Use `fit_transform()` on training data and `transform()` on testing data to prevent data leakage.

## 3. Model Training & Prediction
```python
model.fit(X_train_scaled, y_train)
pred = model.predict(X_test_scaled)
prob = model.predict_proba(X_test_scaled)[:, 1]
```
- `fit()` trains the model.
- `predict()` returns class labels.
- `predict_proba()` returns probabilities; `[:, 1]` selects class 1.

## 4. Classification Metrics
- Accuracy: Overall correct predictions.
- Precision = TP / (TP + FP): Correctness of positive predictions.
- Recall = TP / (TP + FN): How many actual positives were detected.
- F1-score: Balance between precision and recall.

## 5. Confusion Matrix
```python
cm = confusion_matrix(y_test, pred)
tn, fp, fn, tp = cm.ravel()
```
- TN: Correct negative; FP: False positive.
- FN: False negative; TP: Correct positive.

## 6. Threshold Selection
```python
pred = (prob >= 0.5).astype(int)
```
- Converts probabilities into class labels.
- Lower threshold generally increases recall and false positives.
- Higher threshold generally increases precision and false negatives.
- Choose based on business costs.

## 7. ROC Curve & AUC
```python
fpr, tpr, thresholds = roc_curve(y_test, prob)
auc = roc_auc_score(y_test, prob)
```
- TPR = Recall; FPR = FP / (FP + TN).
- ROC plots TPR against FPR at different thresholds.
- AUC measures the model's ability to distinguish classes.
- AUC = 1: Perfect; 0.5: Random-like.

## 8. Business Understanding
- High recall: Important when missing positive cases is costly.
- High precision: Important when false alarms are costly.
- Accuracy can mislead on imbalanced data.
- Choose evaluation metrics and thresholds according to business needs.
