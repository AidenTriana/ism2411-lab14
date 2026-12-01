import pandas as pd

df = pd.read_csv('data/messy_sales.csv')

#exercise 1
print('--- info ---')
print(df.info())
print('\n--- missing values ---')
print(df.isnull().sum())
#order id is stored as a string, in stead of a float
#quantity sold is stored as a float64 in stead of an int64
#there are missing values in the columns 'order_id', 'quantity_sold', and 'unit_price'

