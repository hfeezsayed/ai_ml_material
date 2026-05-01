#step1
import pandas as pd
import matplotlib.pyplot as plt


data = {
    'Product': ['Pen', 'Pen', 'Book', 'Book', 'Pencil', 'Pencil'],
    'City': ['Mumbai', 'Delhi', 'Mumbai', 'Delhi', 'Mumbai', 'Delhi'],
    'Price': [10, 12, 50, 55, 5, 6],
    'Quantity': [100, 150, 60, 40, 200, 180]
}

df = pd.DataFrame(data)

#step2 - FIRST LOOK AT DATA
df.head()
df.info()
df.describe()
#all those three checked - 
#1. There is no missing value
#2. Price and Quantities are numeric
#3. Clean Dataset

#step3 - BUSINESS QUESTIONS
#write the below question before the next step
# 1️⃣ Product-wise total sales (Quantity)
# 2️⃣ City-wise total sales
# 3️⃣ Product-wise average price
# 4️⃣ City + Product performance

#step4 - ANALYSIS + VISUALIZATION
#Q1: Product-wise Total Quantity
prod_qty = df.groupby('Product')['Quantity'].sum()

prod_qty.plot(kind='bar', title='Total Quantity Sold per Product')
plt.ylabel('Quantity')
plt.show()
#above code with bar chart - Pencil is most selling product and the volume is lower

#Q2: City-wise Total Quantity
city_qty = df.groupby('City')['Quantity'].sum()

city_qty.plot(kind='bar', title='Total Quantity Sold per City')
plt.ylabel('Quantity')
plt.show()
#Delhi is performing better compare to Mumbai as bar chart

#Q3: Product-wise Average Price
avg_price = df.groupby('Product')['Price'].mean()

avg_price.plot(kind='bar', title='Average Price per Product')
plt.ylabel('Price')
plt.show()
#Book is the high-price product, Pencil low-price but high-volume.

# Q4: Product + City Analysis (ADVANCED 🔥)
pc_qty = df.groupby(['Product', 'City'])['Quantity'].sum().unstack()

pc_qty.plot(kind='bar', title='Product Sales by City')
plt.ylabel('Quantity')
plt.show()
#pencil is the strong in both cities
#pen is more sell in karanchi than lahore

#insight summary of project
# Pencil highest-selling product hai (volume driver)
# Book revenue product ho sakta hai (high price, low volume)
# Delhi market thodi stronger hai
# Pricing aur quantity ka inverse relation dikh raha hai


