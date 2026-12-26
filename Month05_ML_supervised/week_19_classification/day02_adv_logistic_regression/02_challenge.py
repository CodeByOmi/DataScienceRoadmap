# Insurance policy renewal prediction
# An insurance company wants to identify customers who may not renew their policies.


import numpy as np 
import pandas as pd


df_insurance = pd.DataFrame({
    "Customer_Age": [22,35,48,29,55,41,31,60,26,45,
                     38,52,24,58,33,47,28,63,40,50],
    "Annual_Premium": [8000,15000,22000,10000,25000,18000,
                       12000,28000,9000,20000,16000,24000,
                       8500,27000,11000,21000,9500,30000,17000,23000],
    "Claims_Last_Year": [0,1,2,0,3,1,0,2,0,2,
                         1,3,0,2,1,2,0,3,1,2],
    "Customer_Tenure": [1,5,8,2,10,6,3,12,1,7,
                        5,9,1,11,4,8,2,13,6,9],
    "Renewed": [0,1,1,0,1,1,0,1,0,1,
                1,0,0,1,1,0,0,1,1,0]
})



x = df_insurance.drop("Renewed",axis=1)
y = df_insurance["Renewed"]

from sklearn.model_selection import train_test_split

x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.25,random_state=42,stratify=y)

from sklearn.preprocessing import StandardScaler

scalar = StandardScaler()

x_trained_scaled = scalar.fit_transform(x_train)
x_test_scaled = scalar.transform(x_test)

from sklearn.linear_model import LogisticRegression

model = LogisticRegression()

model.fit(x_trained_scaled,y_train)

y_pred = model.predict(x_test_scaled)

y_prob = model.predict_proba(x_test_scaled)[:,1]


results = pd.DataFrame({
    "Actual" : y_test.values,
    "Predicted" : y_pred,
    "Churn_probabilities" : y_prob
})

print(results.sort_values(by="Churn_probabilities",ascending=False))