# Week 19 Day 3 – Classification Metrics

- TP: Actual 1, Predicted 1
- TN: Actual 0, Predicted 0
- FP: Actual 0, Predicted 1
- FN: Actual 1, Predicted 0

- Accuracy = (TP + TN) / Total
- Precision = TP / (TP + FP)
- Recall = TP / (TP + FN)
- F1 = 2 * (P * R) / (P + R)

Scikit-learn:
- confusion_matrix()
- accuracy_score()
- precision_score()
- recall_score()
- f1_score()
- classification_report()

Remember:
- Precision focuses on false positives.
- Recall focuses on false negatives.
- F1 balances precision and recall.
- Accuracy can mislead with imbalanced classes.