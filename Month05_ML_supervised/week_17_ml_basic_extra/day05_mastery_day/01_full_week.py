# Scenario: Manufacturing quality analytics

# A manufacturing company wants to predict how many kilograms of material will be wasted during daily production.
# The company wants to reduce waste and improve production efficiency.
# Your job is to build and evaluate regression models, identify possible data leakage, and select a reliable model.



import pandas as pd

factory = pd.DataFrame({
    "Machine_Hours": [
        6,7,8,5,9,8,6,10,7,9,
        5,8,7,9,6,10,8,7,5,9,
        8,6,10,7,9,5,8,6,10,7
    ],
    "Material_Used_Kg": [
        500,550,620,450,700,650,520,780,560,720,
        430,640,580,710,510,790,660,570,440,730,
        630,530,800,590,740,460,670,540,810,600
    ],
    "Machine_Age_Years": [
        2,3,5,1,6,4,2,8,3,7,
        1,5,4,6,2,9,5,3,1,7,
        4,2,8,3,6,1,5,2,9,4
    ],
    "Room_Temp_C": [
        25,27,30,24,32,29,26,34,28,31,
        23,30,27,33,25,35,29,26,24,32,
        28,25,34,27,31,23,30,26,35,28
    ],
    "Operator_Experience_Years": [
        5,4,2,8,1,3,6,1,5,2,
        9,3,4,2,7,1,3,6,8,2,
        4,7,1,5,2,9,3,6,1,5
    ],
    "Previous_Day_Waste_Kg": [
        12,15,20,9,24,18,13,28,16,22,
        8,19,14,25,11,30,18,15,9,23,
        17,12,29,14,24,8,20,13,31,16
    ],
    "Post_Inspection_Adjustment_Kg": [
        3,4,6,2,7,5,3,8,4,7,
        2,5,4,7,3,9,5,4,2,7,
        5,3,8,4,7,2,6,3,9,4
    ],
    "Waste_Kg": [
        14,17,23,10,27,20,15,32,18,25,
        9,21,16,28,13,34,21,17,11,26,
        19,14,33,16,27,10,23,15,36,18
    ]
})



# Task 1 — Understand the data


x = factory.drop(columns=["Waste_Kg","Post_Inspection_Adjustment_Kg"])
y = factory["Waste_Kg"]





# Task 2 — Split the data

from sklearn.model_selection import train_test_split

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.20, random_state=42)





# Task 3 — Build three models


from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor


models = {
    "Linear Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("model", LinearRegression())
        ]),

    "Decision Tree Depth 2": DecisionTreeRegressor(max_depth=2,random_state=42),

    "Decision Tree Depth 5": DecisionTreeRegressor(max_depth=5,random_state=42)
}




# Task 4 — Training and test performance

from sklearn.metrics import mean_squared_error

for name, model in models.items():

    model.fit(x_train, y_train)

    train_predictions = model.predict(x_train)
    test_predictions = model.predict(x_test)

    train_mse = mean_squared_error(
        y_train, train_predictions
    )

    test_mse = mean_squared_error(
        y_test, test_predictions
    )

    print(name)
    print("Training MSE:", train_mse)
    print("Testing MSE:", test_mse)
    print()




    # Task 5 — Cross-validation

from sklearn.model_selection import KFold, cross_val_score


kf = KFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

for name, model in models.items():

    scores = cross_val_score(
        model,
        x_train,
        y_train,
        cv=kf,
        scoring="neg_mean_squared_error"
    )

    mse_scores = -scores

    print(name)
    print("MSE scores:", mse_scores)
    print("Mean MSE:", mse_scores.mean())
    print("Standard Deviation:", mse_scores.std())
    print()