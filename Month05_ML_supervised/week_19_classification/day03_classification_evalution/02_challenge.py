# Scenario: Fraud detection for an online payment company
# An online payment company has developed a model to identify fraudulent transactions.

# - 0 = Genuine transaction
# - 1 = Fraudulent transaction

# Given confusion matrix:

# Actual / Predicted	Predicted 0	Predicted 1
# Actual 0	                 850	50
# Actual 1	                  30	70

actual = ([0] * 900 +[1] * 100)

predicted = ([0] * 850 +[1] * 50 +[0] * 30 +[1] * 70)



from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

print("Confusion Matrix:")
print(confusion_matrix(actual, predicted))

print("Accuracy:", accuracy_score(actual, predicted))
print("Precision:", precision_score(actual, predicted))
print("Recall:", recall_score(actual, predicted))
print("F1 Score:", f1_score(actual, predicted))

print(classification_report(actual, predicted))