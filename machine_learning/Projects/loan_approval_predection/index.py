import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

data = {
    'Income':        [25, 40, 60, 80, 30, 90, 55, 20, 75, 45],
    'CreditScore':  [600, 650, 700, 750, 620, 780, 690, 580, 740, 660],
    'LoanAmount':   [5, 10, 15, 20, 8, 25, 12, 4, 18, 9],
    'Approved':     [0, 1, 1, 1, 0, 1, 1, 0, 1, 1]
}

df = pd.DataFrame(data)

# features and label
x = df[['Income', 'CreditScore', 'LoanAmount']]
y = df[['Approved']]

# STEP4: Train / Test split
X_train, X_test, y_train, y_test = train_test_split(
    x, y, test_size=0.3, random_state=42
)

# Decision Tree model
model = DecisionTreeClassifier(
    max_depth=3,
    random_state=42
)
model.fit(X_train, y_train.values.ravel())

y_pred = model.predict(X_test)

print("Actual vs Predicted Approval:")
print(pd.DataFrame({
    'Actual_Approval': y_test.values.ravel(),
    'Predicted_Approval': y_pred
}))

accuracy = accuracy_score(y_test, y_pred)
print("\nAccuracy:", accuracy)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# NEW LOAN APPLICANT
new_applicant = pd.DataFrame([[70, 720, 15]],
                             columns=x.columns)

print("\nPrediction for new applicant:", model.predict(new_applicant))


#interview explanation
#I used a Decision Tree for loan approval because it provides clear, interpretable decision rules and aligns well with business risk analysis.