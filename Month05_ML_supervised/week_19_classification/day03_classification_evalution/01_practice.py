# Concept 1 — Confusion Matrix

actual =    [0, 0, 1, 1, 1, 0, 1, 0]
predicted = [0, 1, 1, 0, 1, 0, 0, 0]

from sklearn.metrics import confusion_matrix

cm = confusion_matrix(actual,predicted)

print(cm)




# Concept 2 — Accuracy

from sklearn.metrics import accuracy_score

accuracy = accuracy_score(actual,predicted)

print(accuracy*100,"%")




# Concept 3 — Precision

from sklearn.metrics import precision_score

precision = precision_score(actual, predicted)

print(precision)





# Concept 4 — Recall

from sklearn.metrics import recall_score

recall = recall_score(actual, predicted)

print(recall)




# Concept 5 — F1-score


from sklearn.metrics import f1_score

f1 = f1_score(actual, predicted)

print(f1)





# Concept 6 — Evaluate a model using classification_report()

from sklearn.metrics import classification_report

print(classification_report(actual, predicted))