#Step 1: Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

#Step 2: Create dataset
data = {
    'area': [8000, 900, 1200, 1500, 1800],
    'price':[50000, 60000, 75000, 90000, 120000]
}

df = pd.DataFrame(data)

#Step 3: Features and Label
x = df[['area']] #feature (input)
y = df[['price']] #label (output)

#Step 4: Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)
# Train → machine ko sikhana
# Test → machine ko exam dena
# test_size=0.2 = 20% data exam ke liye

#Step 5: Train the model
model = LinearRegression()
model.fit(X_train, y_train)
#At this step, the model learns the best line.

#Step 6: Make predictions
y_pred = model.predict(X_test)
print(y_pred)

#compare
pd.DataFrame({
    'Actual_Price': y_test.values,
    'Predicted_Price': y_pred
})

# 6️⃣ Model Evaluation (Very Important)
# MAE – Mean Absolute Error
mae = mean_absolute_error(y_test, y_pred)
# MSE – Mean Squared Error
mse = mean_squared_error(y_test, y_pred)
#R² Score (Interview Favorite)
r2 = r2_score(y_test, y_pred)

mae, mse, r2
# Train → machine ko sikhana
# Test → machine ko exam dena
# test_size=0.2 = 20% data exam ke liye

new_size = [[1300]]   # 1300 sqft
predicted_price = model.predict(new_size)
predicted_price
