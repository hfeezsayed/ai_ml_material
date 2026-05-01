#Missing value = Data that doesn't exist
#example
#1. If customer did not provide "AGE"
#2. If salary are blank
#3. If city missing etc

#ex1
import pandas as pd
import numpy as np

data = {
    'Name': ['Ali', 'Ahmed', 'Sara', 'Ayesha'],
    'Age': [25, np.nan, 30, np.nan],
    'Salary': [50000, 60000, np.nan, 55000]
}

df = pd.DataFrame(data)
print(df)
#      Name   Age   Salary
# 0     Ali  25.0  50000.0
# 1   Ahmed   NaN  60000.0
# 2    Sara  30.0      NaN
# 3  Ayesha   NaN  55000.0


#DETECT MISSING VALUES 🔍
df.isnull() #it DETECT MISSING VALUES
#and gives the below output
#TRUE - missing value present
#  Name    Age   Salary
# 0 False  False   False
# 1 False   True   False
# 2 False  False    True
# 3 False   True   False

#Count missing values
df.isnull().sum()
# Name      0
# Age       2
# Salary    1

#FILL MISSING VALUES || Fill with MEAN (NUMERIC DATA 🔥)
df['Age'].fillna(df['Age'].mean())
# 0    25.0
# 1    27.5
# 2    30.0
# 3    27.5
# Name: Age, dtype: float64
df['Salary'].fillna(df['Salary'].mean())
# 0    50000.0
# 1    60000.0
# 2    55000.0
# 3    55000.0
# Name: Salary, dtype: float64

#Fill with MEDIAN (OUTLIERS ho to)

df['Age'].fillna(df['Age'].median())
# 0    25.0
# 1    27.5
# 2    30.0
# 3    27.5
# Name: Age, dtype: float64

#Fill with MODE (TEXT DATA)
df['Name'].fillna(df['Name'].mode()[0])
# 0       Ali
# 1     Ahmed
# 2      Sara
# 3    Ayesha
# Name: Name, dtype: object


#Permanent change
df['Age'].fillna(df['Age'].mean(), inplace=True)


