#🎯 Project: Student Marks Prediction
    # Problem Statement
    # “Agar student kitne hours padhta hai,
    # toh uske marks kitne aa sakte hain?”
    # 👉 Regression problem

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

#Data
data = {
    'Hours_studied': [1, 2, 3, 4, 5, 6, 7, 8],
    'Marks': [35, 40, 50, 55, 65, 70, 80, 85]
}

df = pd.DataFrame(data)
df

#feature and label
x = df[['Hours_Studied']] #features
y = df['Marks'] #Label

#Train | Test Split
X_train, X_test, y_train, y_test = train_test_split(
    x, y, test_size=0.25, random_state=42
)

#🧩 STEP 5: MODEL TRAINING
model = LinearRegression()
model.fit(X_train, y_train)

#🧩 STEP 5: MODEL TRAINING
y_pred = model.predict(X_test)

pd.DataFrame({
    'Actual_Marks': y_test.values,
    'Predicted_Marks': y_pred
})

# 🧩 STEP 7: PREDICTION
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

mae, r2

#🧩 STEP 8: NEW STUDENT PREDICT 🔥
model.predict([[6]])
