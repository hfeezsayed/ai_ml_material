import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

data = {
    'Hours_Studied': [1, 2, 3, 4, 5, 6, 7, 8],
    'Attendance':   [60, 65, 70, 72, 80, 85, 90, 95],
    'Result':       [0, 0, 0, 0, 1, 1, 1, 1]  # 0=Fail, 1=Pass
}

df = pd.DataFrame(data)
df

x = df[['Hours_Studied', 'Attendance']]
y = df['Result']

X_train, X_test, y_train, y_test = train_test_split(
    x, y, test_size=0.25, random_state=42
)

model = LogisticRegression()
model.fit(X_train, y_train)


y_pred = model.predict(X_test)
pd.DataFrame({
    'Actual_Result': y_test.values,
    'Predicted_Result': y_pred
})

accuracy = accuracy_score(y_test, y_pred)
print(accuracy)

confusion_matrix(y_test, y_pred)

#module wise ouput
print("X_train:\n", X_train)
print("\nX_test:\n", X_test)
print("\ny_train:\n", y_train)
print("\ny_test:\n", y_test)

#pro output style
results = pd.DataFrame({
    'Hours_Studied': X_test['Hours_Studied'],
    'Attendance': X_test['Attendance'],
    'Actual_Result': y_test.values,
    'Predicted_Result': y_pred
})

results