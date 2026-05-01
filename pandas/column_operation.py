import pandas as pd

data = {
    'Product': ['Pen', 'Book', 'Pencil'],
    'Price': [10, 50, 5],
    'Quantity': [100, 50, 200]
}

df = pd.DataFrame(data)
print(df)
df.rename(columns={'Price': 'Unit Price'}, inplace=True) #Rename ONE column #inplace=True means orignal can be change without new creation
print(df)
df.rename(columns={
    'Product': 'Item',
    'Quantity': 'Stock'
}, inplace=True) #Rename MULTIPLE columns
print(df)


######################################
#New Column banana (Calculation se) 🔥
#Total Cost = Price × Quantity
import pandas as pd
data = {
    'Product': ['Pen', 'Book', 'Pencil'],
    'Price': [10, 50, 5],
    'Quantity': [100, 50, 200]
}

df = pd.DataFrame(data)
df['Total_Cost'] = df['Price'] * df['Quantity'] #'Total_Cost' is the new column added
df['Discount_Price'] = df['Price'] * 0.9
print(df)
df.drop('Total_Cost', axis=1, inplace=True) #Drop ONE column means delete the column
df.drop(['Quantity'], axis=1, inplace=True) #Drop MULTIPLE columns
