#GroupBy  →  Summary table  →  Visualization  →  Insight
import pandas as pd

data = {
    'Product': ['Pen', 'Pen', 'Book', 'Book', 'Pencil', 'Pencil'],
    'City': ['Lahore', 'Karachi', 'Lahore', 'Karachi', 'Lahore', 'Karachi'],
    'Price': [10, 12, 50, 55, 5, 6],
    'Quantity': [100, 150, 60, 40, 200, 180]
}

df = pd.DataFrame(data)
prod_qty = df.groupby('Product')['Quantity'].sum() #this will find which product sell most
prod_qty
# Product
# Book      100
# Pen       250
# Pencil    380
# Name: Quantity, dtype: int64
prod_qty.plot(kind='bar', title='Total Quantity Sold per Product') 
#above line shows PRODUCT-WISE TOTAL QUANTITY → BAR CHART 🔥
city_qty = df.groupby('City')['Quantity'].sum()
city_qty.plot(kind='bar', title='Total Quantity Sold per City')
#the above code - bar chart - Karachi slightly zyada sell kar raha hai Lahore se.
avg_price = df.groupby('Product')['Price'].mean()
avg_price.plot(kind='bar', title='Average Price per Product')
#the above code - bar chart - Book is the expensive product, Pencil cheapest.
pc_qty = df.groupby(['Product', 'City'])['Quantity'].sum().unstack()
pc_qty
pc_qty.plot(kind='bar', title='Product Sales by City')
#the above code - bar chart - pencil is strong in both cities 
#pen is more sell in karanchi compare to Lahore

