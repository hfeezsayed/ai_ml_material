import pandas as pd

data = {
    'Product': ['Pen', 'Book', 'Pencil', 'Notebook'],
    'Price': [10, 50, 5, 80],
    'Quantity': [100, 50, 200, 30]
}

df = pd.DataFrame(data)
print(df)
df.sort_values(by='Price') #sort the rows by value
df.sort_values(by='Price', ascending=False) #Descending order (High → Low)
df.sort_values(by=['Price', 'Quantity'])#Sort by MULTIPLE columns 🔥
df.sort_values(by='Product') #Sort by TEXT (Alphabetical)
df.sort_values(by='Product', ascending=False) #Reverse alphabetical
df.sort_values(by='Price', inplace=True) #Permanent change

