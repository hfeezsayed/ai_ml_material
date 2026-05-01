import pandas as pd

s = pd.Series([10, 20, 30, 40, 50])
print(s)

#output => single column with indexing
# 0    10
# 1    20
# 2    30
# 3    40
# 4    50
# dtype: int64


#Custom Index
s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
print(s)
#output with custom indexing
# a    10
# b    20
# c    30
print(s['b']) #access value that is #20
print(s[1]) #access value that is #20.


#Series from Dictionary (VERY COMMON)
data = {'Math': 85, 'science': 90, 'English': 78}
marks = pd.Series(data)
print(marks)

#output
# Math       85
# science    90
# English    78
# dtype: int64


#What is DataFrame?
#A table of rows & columns exp: Excel sheet, SQL Table

data = {
    'Name': ['Hafeez', 'Manzar', 'Faizan'],
    'Marks': ['85', '90', '70'],
    'City': ['Mumbai', 'Delhi', 'Chennai']
}
df = pd.DataFrame(data)
print(df)
#output
#     Name Marks     City
# 0  Hafeez    85   Mumbai
# 1  Manzar    90    Delhi
# 2  Faizan    70  Chennai
print(df['Marks']) #specific access column
# 0    85
# 1    90
# 2    70
# Name: Marks, dtype: object
df[['Name', 'City']]
# Name	City
# 0	Hafeez	Mumbai
# 1	Manzar	Delhi
# 2	Faizan	Chennai

