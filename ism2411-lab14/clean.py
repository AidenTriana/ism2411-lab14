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

#ex2

df.columns = df.columns.str.lower().str.replace(' ', '_')
print('\nUpdated columns:', df.columns.tolist())

#ex3
print('\nShape before dropping missing IDs:', df.shape)

df = df.dropna(subset=['order_id', 'order_date'])

if df['quantity_sold'].isnull().sum() > 0:
    df['quantity_sold'] = df['quantity_sold'].fillna(df['quantity_sold'].median())

print('Shape after dropping missing values:', df.shape)
print('remaining nulls:\n', df.isnull().sum())

#ex4
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
print('\nDates converted to Nat:', df['order_date'].isnull().sum())

df['unit_price'] = (
    df['unit_price']
    .astype(str)
    .str.replace('$', '', regex=False)
    .str.replace(',', '', regex=False)
    .astype(float)
)

df['unit_price'] = df['unit_price'].fillna(df['unit_price'].mean())

df['quantity_sold'] = df['quantity_sold'].astype(int)
df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)
print('\nUpdated data types:\n', df.dtypes)


#ex5
print('\nDuplicate rows found:', df.duplicated().sum())
df = df.drop_duplicates()
print('Shape after dropping duplicates:', df.shape)

#ex6
print('\n--- summary statistics ---')
print(df.describe())

#explanations: negative values in quantity_sold and unit_price are likely due to data entry errors. Outliers in revenue may be due to unusually large orders or pricing errors.
#max quantity_sold is 9999 is an outlier, as it is significantly higher than the mean and median values. This could be a data entry error or an unusually large order. Further investigation may be needed to determine the cause of this outlier.

df = df[df['quantity_sold'] != 9999]
print('shape after removing 9999 placeholder:', df.shape)

#ex7
df.to_csv('data/cleaned_sales.csv', index=False)

test_load = pd.read_csv('data/cleaned_sales.csv')
print('\n--- reload without phrase_dates ---')
print(test_load.info())


