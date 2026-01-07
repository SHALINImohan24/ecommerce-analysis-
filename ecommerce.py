
import mysql.connector
import pandas as pd

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="accord",
    database="ecommerce_db"
)

query = """
SELECT
  o.order_id,
  STR_TO_DATE(o.order_date, '%d-%m-%Y') AS order_date,
  o.state,
  o.city,
  d.category,
  d.sub_category,
  d.quantity,
  d.amount,
  d.profit
FROM list_of_orders o
JOIN order_details d
ON o.order_id = d.order_id;
"""

df = pd.read_sql(query, conn)

print("head:",df.head())
print("shape:",df.shape)
print("info:",df.info())
print("nulls:",df.isnull().sum())

df['order_date'] = pd.to_datetime(df['order_date'])
print(df['order_date'])
df = df[df['amount'] >= 0]
print(df)
df = df[df['quantity'] > 0]
print(df)

print(df[['amount', 'profit']].sum())
print(df.groupby('category')['amount'].sum().sort_values(ascending=False))
print(df.groupby('state')['amount'].sum().sort_values(ascending=False))
df['month'] = df['order_date'].dt.to_period('M')
print(df['month'])
print(df.groupby('month')['amount'].sum())

print(df.isnull().values.any())
print(df.isnull().sum())

