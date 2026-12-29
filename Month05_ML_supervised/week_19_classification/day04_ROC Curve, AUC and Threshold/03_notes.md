# Week 19 Day 4 – ROC and AUC

- Threshold converts probability into class 0 or 1.
- Lower threshold generally increases positive predictions.
- TPR = TP / (TP + FN) = Recall
- FPR = FP / (FP + TN)

ROC:
- X-axis = FPR
- Y-axis = TPR
- roc_curve(y_true, y_score)

AUC:
- roc_auc_score(y_true, y_score)
- 1.0 = Perfect ranking
- 0.5 = Random-like ranking

Threshold selection:
- High recall: reduce missed positives.
- High precision: reduce false positives.
- Choose based on business costs.

Use predict_proba()[:, 1] for positive-class probability.