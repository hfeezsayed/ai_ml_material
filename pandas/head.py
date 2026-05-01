#We always follows the below dataFrame for data scientist
#use cases => data check when loads csv
#head()
import pandas as pd

data = {
    'Product': ['Pen', 'Book', 'Pencil'],
    'Price': [10, 50, 5],
    'Quantity': [100, 50, 200]
}

df = pd.DataFrame(data)
#df.head() #it will show complete datafrmae
#df.head(2) #it will show first two rows
