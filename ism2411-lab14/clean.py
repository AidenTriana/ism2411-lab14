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

#selfass
# for me droppingthe rows feels the most ambiguous, as it could lead to loss of potentially valuable data. However, filling missing values with the median or mean is a common practice to maintain the dataset's integrity while minimizing bias.

#someone who didn't know code might not fully understand my comments about what could have been wrong, however, they would understand that I am cleaning the data and making it more usable for analysis. They might also understand that I am trying to make the data more consistent and easier to work with by standardizing column names and data types.

#the most important thing I noticed about this dataset is that there are missing values and inconsistencies in the data types, which can affect the accuracy of any analysis performed on the data. By cleaning the data, I am ensuring that it is more reliable and easier to work with for future analysis.


