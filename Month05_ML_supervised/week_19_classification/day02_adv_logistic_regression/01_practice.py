import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

df = pd.DataFrame({
    "Monthly_Bill": [500,800,1200,400,1500,700,900,300,1100,600,
                     1400,450,1000,750,1300,550,850,350,1250,650],
    "Tenure_Months": [24,5,3,36,2,18,8,48,4,30,
                      2,40,6,20,3,32,10,45,5,28],
    "Support_Calls": [1,5,7,0,8,2,4,0,6,1,
                      9,0,5,2,7,1,3,0,8,2],
    "Churn": [0,1,1,0,1,0,1,0,1,0,
              1,0,1,0,1,0,0,0,1,0]
})


print(df.shape)

x = df.drop("Churn", axis=1)
y  = df["Churn"] 


x_train,x_test,y_train,y_test = train_test_split(x,y, test_size=0.20, random_state=42, stratify=y)


print("Training records:", len(x_train))
print("Testing records:", len(x_test))

print("\nOriginal churn proportions:")
print(y.value_counts(normalize=True))

print("\nTraining churn proportions:")
print(y_train.value_counts(normalize=True))

print("\nTesting churn proportions:")
print(y_test.value_counts(normalize=True))




scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(x_train)
X_test_scaled = scaler.transform(x_test)

model = LogisticRegression(max_iter=1000)

model.fit(X_train_scaled,y_train)

predictions = model.predict(X_test_scaled)
probabilities = model.predict_proba(X_test_scaled)[:,1]

print("prediction:", predictions)
print("probabilities:", probabilities)

print("inercept:", model.intercept_)
print("coefficiant:", model.coef_)


results = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": predictions,
    "Churn_Probability": probabilities
})

print(results)

sorted_results = results.sort_values(
    by="Churn_Probability",
    ascending=False
)

print("\nSorted results:")
print(sorted_results)


thresholds = [0.3, 0.5, 0.7]

for threshold in thresholds:

    custom_predictions = (probabilities >= threshold).astype(int)

    print("\nThreshold:", threshold)
    print("Predictions:", custom_predictions)
    print("Predicted churn:", custom_predictions.sum())


    new_customer = pd.DataFrame({
    "Monthly_Bill": [1100],
    "Tenure_Months": [4],
    "Support_Calls": [6]
})

# Use the already fitted scaler
new_customer_scaled = scaler.transform(new_customer)

# Probability
new_probability = model.predict_proba(
    new_customer_scaled
)[:, 1]

print("Churn probability:", new_probability[0])

# Threshold 0.5
prediction_05 = (new_probability >= 0.5).astype(int)

# Threshold 0.7
prediction_07 = (new_probability >= 0.7).astype(int)

print("Prediction at 0.5:", prediction_05)
print("Prediction at 0.7:", prediction_07)