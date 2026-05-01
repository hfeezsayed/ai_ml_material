import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

data = {
    'MonthlyCharges': [20, 30, 40, 70, 80, 90, 25, 35, 60, 85],
    'Tenure':         [1, 2, 3, 12, 24, 36, 2, 4, 18, 30],
    'Churn':          [1, 1, 1, 0, 0, 0, 1, 1, 0, 0]
}

df = pd.DataFrame(data)

x = df[['MonthlyCharges', 'Tenure']]
y = df[['Churn']]

X_train, X_test, y_train, y_test = train_test_split(
    x, y, test_size=0.3, random_state=42
)

model = LogisticRegression()
model.fit(X_train, y_train.values.ravel())

X_test_df = pd.DataFrame(X_test, columns=x.columns)
y_pred = model.predict(X_test_df)

print("Actual vs Predicted Churn:")
print(pd.DataFrame({
    'Actual_Churn': y_test['Churn'],
    'Predicted_Churn': y_pred
}))

accuracy = accuracy_score(y_test, y_pred)
print("\nAccuracy:", accuracy)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

y_prob = model.predict_proba(X_test_df)[:, 1]
custom_pred = (y_prob >= 0.6).astype(int)
print("\nCustom Confusion Matrix:")
print(confusion_matrix(y_test, custom_pred))

new_customer = pd.DataFrame([[75, 3]], columns=x.columns)
print("\nPrediction for new customer:", model.predict(new_customer))