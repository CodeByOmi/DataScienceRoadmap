# Concept 1 — Classification threshold and its impact

import numpy as np
import pandas as pd 

probabilities = np.array([0.90, 0.75, 0.60, 0.40, 0.20])

pred_05 = (probabilities >= 0.5).astype(int)
pred_07 = (probabilities >= 0.7).astype(int)

print("Threshold 0.5:", pred_05)
print("Threshold 0.7:", pred_07)




# Concept 2 — TPR and FPR

from sklearn.metrics import confusion_matrix

actual = [0, 0, 0, 0, 1, 1, 1, 1]
predicted = [0, 0, 1, 0, 0, 1, 1, 1]

tn, fp, fn, tp = confusion_matrix(actual, predicted).ravel()


tpr = tp / (tp + fn)
fpr = fp / (fp + tn)

print("TPR:", tpr)
print("FPR:", fpr)




# Concept 3 — ROC Curve

from sklearn.metrics import roc_curve
import matplotlib.pyplot as plt

actual = np.array([0, 0, 0, 0, 1, 1, 1, 1])

probabilities = np.array([
    0.10, 0.30, 0.40, 0.60,
    0.45, 0.65, 0.80, 0.90
])


fpr, tpr, thresholds = roc_curve(actual,probabilities,)

plt.plot(fpr,tpr,label="Model Roc")
plt.plot([0,1],[0,1], linestyle="--", label="Random")

plt.xlabel("Fpr")
plt.ylabel("Tpr")
plt.title("roc_curve")

plt.legend()
plt.show()





# Concept 4: AUC — Area Under the Curve

from sklearn.metrics import roc_auc_score

auc = roc_auc_score(actual,probabilities)

print("auc:", auc)



# Concept 5: Comparing thresholds using precision, recall and F1

from sklearn.metrics import precision_score,recall_score,f1_score

actual = np.array([
    0, 0, 0, 0, 0, 0, 1, 1, 1, 1
])

probabilities = np.array([
    0.10, 0.20, 0.35, 0.40, 0.55,
    0.60, 0.45, 0.65, 0.80, 0.90
])


thresholds = [0.3,0.5,0.7]

for i in thresholds:
    predicted = (probabilities >= i).astype(int)

    precision = precision_score(actual, predicted)
    recall = recall_score(actual, predicted)
    f1 = f1_score(actual, predicted)

    print("Threshold:", i)
    print("Precision:", precision)
    print("Recall:", recall)
    print("F1:", f1)