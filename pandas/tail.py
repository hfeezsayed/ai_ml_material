import pandas as pd

data = {
    'Product': ['Pen', 'Book', 'Pencil'],
    'Price': [10, 50, 5],
    'Quantity': [100, 50, 200]
}

df = pd.DataFrame(data)
df.tail() #it shows whole dataframe
df.tail(1)# it shows last row
df.tail(2)# it shows last 2 rows so this will start from end row
df.info() #it will show complete summary of dataframe
df.head(1) #it will show the head row
#why is this use cases => Total rows, Column names, Data types and Missing values (nulls)
#output of df.info()
# <class 'pandas.core.frame.DataFrame'>
# RangeIndex: 3 entries, 0 to 2
# Data columns (total 3 columns):
#  Product     3 non-null object
#  Price       3 non-null int64
#  Quantity    3 non-null int64
df.describe() #Statistics Summary 🔥 isse kya pata chalta hai => Mean, Std deviation, Min / Max and Distribution idea
#Numerical columns ka stats deta hai
#below output of df.describe()
#        Price   Quantity
# count   3.0     3.0
# mean   21.6   116.6
# std    23.0    76.3
# min     5.0    50.0
# max    50.0   200.0


#🔥 GOLDEN RULE (YAAD RAKHO)
#CSV load karte hi always ye 4 chalao 👇
df.head()
df.tail()
df.info()
df.describe()

