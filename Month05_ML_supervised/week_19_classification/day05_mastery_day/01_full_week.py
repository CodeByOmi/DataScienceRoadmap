# Business scenario: Insurance claim fraud detection
# An insurance company wants to identify potentially fraudulent claims before approving payments.

# The company has historical claim information and wants to train a Logistic Regression model to predict whether a claim is fraudulent.

import pandas as pd

df = pd.DataFrame({
    "Claim_Amount": [
        5000, 8000, 12000, 15000, 20000,
        25000, 30000, 35000, 40000, 45000,
        50000, 55000, 60000, 65000, 70000,
        75000, 80000, 85000, 90000, 95000,
        100000, 110000, 120000, 130000, 140000,
        150000, 160000, 170000, 180000, 190000,
        200000, 210000, 220000, 230000, 240000,
        250000, 260000, 270000, 280000, 290000
    ],
    "Customer_Age": [
        45, 52, 38, 60, 42, 35, 55, 48, 31, 40,
        29, 50, 37, 44, 33, 28, 56, 39, 30, 47,
        25, 32, 41, 27, 36, 24, 34, 29, 31, 26,
        23, 28, 35, 22, 30, 25, 27, 21, 32, 24
    ],
    "Previous_Claims": [
        0, 1, 0, 1, 0, 0, 2, 1, 0, 1,
        2, 0, 1, 0, 2, 1, 0, 2, 1, 0,
        3, 2, 1, 3, 2, 4, 2, 3, 4, 2,
        5, 3, 4, 5, 3, 6, 4, 5, 6, 4
    ],
    "Fraud": [
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
        1, 1, 1, 1, 1, 1, 1, 1, 1, 1
    ]
})

print(df.head())
print(df.shape)




# Part A — Data preparation



x = df.drop("Fraud", axis=1)
y = df["Fraud"]

print(df.isnull().sum())

print(df['Fraud'].value_counts(normalize=True))


from sklearn.model_selection import train_test_split

x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.20,random_state=42,stratify=y)

from sklearn.preprocessing import StandardScaler

scalar = StandardScaler()

x_train_scaled = scalar.fit_transform(x_train)
x_test_scaled = scalar.transform(x_test)




# Part B — Model building

from sklearn.linear_model import LogisticRegression

model = LogisticRegression()

model.fit(x_train_scaled,y_train)

pred = model.predict(x_test_scaled)

prob = model.predict_proba(x_test_scaled)[:,1]

print("predictions:",pred)
print("probabilities:",prob)

results = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": pred,
    "Churn_Probability": prob
})

print(results)




# Part C — Model evaluation


from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,confusion_matrix,roc_curve,roc_auc_score

accuracy = accuracy_score(y_test,pred)
precision = precision_score(y_test,pred)
recall = recall_score(y_test,pred)
f1 = f1_score(y_test,pred)
cm = confusion_matrix(y_test,pred)
tn,fp,fn,tp = cm.ravel()
fpr , tpr, thresholds = roc_curve(y_test,prob)
auc = roc_auc_score(y_test,prob)

print("Confusion Matrix:\n", cm)

tn, fp, fn, tp = cm.ravel()

print("TN:", tn)
print("FP:", fp)
print("FN:", fn)
print("TP:", tp)

print("ROC-AUC:", auc)





# Part D — Threshold optimization

thresholds_to_test = [0.2, 0.3, 0.4, 0.5, 0.6, 0.7]
    
for threshold in thresholds_to_test:
    predicted  = (prob >= threshold).astype(int)

    cm = confusion_matrix(y_test, predicted)
    
    tn, fp, fn, tp = cm.ravel()
    
    precision = precision_score(y_test, predicted)
    recall = recall_score(y_test, predicted)
    f1 = f1_score(y_test, predicted)

    print("\nThreshold:", threshold)
    print("Confusion Matrix:\n", cm)
    print("TN:", tn, "FP:", fp)
    print("FN:", fn, "TP:", tp)
    print("Precision:", round(precision, 2))
    print("Recall:", round(recall, 2))
    print("F1:", round(f1, 2))




# Part E — ROC curve and AUC

import matplotlib.pyplot as plt

fpr, tpr, thresholds = roc_curve(y_test, prob)

auc = roc_auc_score(y_test, prob)

print("FPR:", fpr)
print("TPR:", tpr)
print("AUC:", auc)

plt.plot(fpr, tpr, label=f"ROC Curve (AUC = {auc:.2f})")

plt.plot([0, 1],[0, 1],linestyle="--",label="Random Classifier")

plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("Fraud Detection ROC Curve")
plt.legend()
plt.show()