#PANDAS – FILTERING ROWS
#select rows on the basis of condition
import pandas as pd

data = {
    'Product': ['Pen', 'Book', 'Pencil', 'Notebook'],
    'Price': [10, 50, 5, 80],
    'Quantity': [100, 50, 200, 30]
}

df = pd.DataFrame(data)
print(df)
df[df['Price'] > 20] #50 80
df[df['Quantity'] >= 100] #100 200


# MULTIPLE CONDITIONS (REAL LIFE 🔥)
# ⚠️ Pandas mein:
# & → AND
# | → OR
# () → MUST use brackets
df[(df['Price'] > 20) & (df['Quantity'] > 40)]
df[(df['Price'] < 10) | (df['Quantity'] > 100)]
df[df['Product'] == 'Pen'] #FILTER BY STRING (TEXT DATA)
#output 0	Pen	10	100
df[df['Product'].isin(['Pen', 'Pencil'])] #filter multiple text values
# 	Product	Price	Quantity
# 0	Pen	10	100
# 2	Pencil	5	200

#FILTER USING query() (CLEAN STYLE)
df.query("Price > 20 and Quantity < 50")
# 	Product	Price	Quantity
# 3	Notebook	80	30

#SAVE FILTERED DATA
filtered_df = df[df['Price'] > 20]
#   Product  Price  Quantity
# 1      Book     50        50
# 3  Notebook     80        30


