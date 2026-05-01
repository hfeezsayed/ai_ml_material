#GroupBy_aggregation -  this is the Heart of Data Analysis
#GroupBy => It's group the data
#Aggregation => find out the summary of every group

import pandas as pd

data = {
    'Product': ['Pen', 'Pen', 'Book', 'Book', 'Pencil', 'Pencil'],
    'City': ['Lahore', 'Karachi', 'Lahore', 'Karachi', 'Lahore', 'Karachi'],
    'Price': [10, 12, 50, 55, 5, 6],
    'Quantity': [100, 150, 60, 40, 200, 180]
}

df = pd.DataFrame(data)
#print(df)
df.groupby('Product')['Quantity'].sum() #Har Product ki total Quantity kitni hai? 
df.groupby('Product')['Price'].mean() #find average price per product
df.groupby('Product')['Quantity'].max() #Max Quantity per Product
df.groupby(['Product', 'City'])['Quantity'].sum() #every Product + City ki total Quantity?
df.groupby('Product').agg({
    'Price': 'mean',
    'Quantity': 'sum'
}) #Mean Price + Mean Price at a time
df.groupby('Product')['Price'].mean().reset_index() #output with reset index

result = df.groupby('Product')['Quantity'].sum().reset_index()
print(result) #output with reset index

#practise on the below 
#Ustaad, groupby practice check karo
# 1️⃣ Product-wise average Price
df.groupby('Product')['Price'].mean()
# Product
# Book      52.5
# Pen       11.0
# Pencil     5.5
# Name: Price, dtype: float64

# 2️⃣ City-wise total Quantity
df.groupby(['City'])['Quantity'].sum()
# City
# Karachi    370
# Lahore     360
# Name: Quantity, dtype: int64

# 3️⃣ Product-wise max Price & total Quantity
df.groupby('Product').agg({
    'Price': 'max',
    'Quantity': 'sum'
}) 
# Price	Quantity
# Product		
# Book	55	100
# Pen	12	250
# Pencil	6	380

# 4️⃣ Product + City wise average Quantity
df.groupby(['Product', 'City'])['Quantity'].mean()
# Product  City   
# Book     Karachi     40.0
#          Lahore      60.0
# Pen      Karachi    150.0
#          Lahore     100.0
# Pencil   Karachi    180.0
#          Lahore     200.0
# Name: Quantity, dtype: float64




