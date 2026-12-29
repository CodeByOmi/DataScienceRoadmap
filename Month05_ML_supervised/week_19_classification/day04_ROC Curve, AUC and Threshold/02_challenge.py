# Hospital appointment no-show prediction

# A hospital wants to predict which patients will miss their scheduled appointments.

# The hospital wants to send reminders to high-risk patients.

# However:
# - Missing a patient who will not attend can waste an appointment slot.
# - Sending unnecessary reminders costs staff time.
# Your task is to build an evaluation process and recommend a suitable threshold.


# 1 = No-show and 0 = Attended.


import numpy as np

actual = np.array([
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    1, 1, 1, 1, 1, 1, 1, 1, 1, 1
])

probabilities = np.array([
    0.10, 0.15, 0.20, 0.25, 0.30,
    0.35, 0.40, 0.45, 0.50, 0.55,
    0.45, 0.50, 0.60, 0.65, 0.70,
    0.75, 0.80, 0.85, 0.90, 0.95
])


# Part A — Threshold evaluation
from sklearn.metrics import precision_score,recall_score,f1_score,confusion_matrix

thresholds_to_test = [0.3, 0.5, 0.7]

for threshold in thresholds_to_test:

    predicted = (probabilities >= threshold).astype(int)

    cm = confusion_matrix(actual, predicted)

    tn, fp, fn, tp = cm.ravel()

    precision = precision_score(actual, predicted)
    recall = recall_score(actual, predicted)
    f1 = f1_score(actual, predicted)

    print("\nThreshold:", threshold)
    print("Confusion Matrix:\n", cm)
    print("TN:", tn, "FP:", fp)
    print("FN:", fn, "TP:", tp)
    print("Precision:", round(precision, 2))
    print("Recall:", round(recall, 2))
    print("F1:", round(f1, 2))




import matplotlib.pyplot as plt

from sklearn.metrics import roc_curve, roc_auc_score

fpr, tpr, thresholds = roc_curve(
    actual,
    probabilities
)

auc = roc_auc_score(actual, probabilities)

print("FPR:", fpr)
print("TPR:", tpr)
print("Thresholds:", thresholds)
print("AUC:", auc)

plt.plot(fpr, tpr, label=f"ROC Curve (AUC = {auc:.2f})")
plt.plot([0, 1], [0, 1], linestyle="--", label="Random Classifier")

plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("Hospital No-Show Prediction - ROC Curve")

plt.legend()
plt.show()