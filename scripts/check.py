
import sqlite3
import pandas as pd

DB_PATH = "C:/Users/user/Desktop/data/ecommerce-data-pipeline/ecommerce.db"

conn = sqlite3.connect(DB_PATH)

# Show full sales table
df = pd.read_sql("SELECT * FROM sales", conn)
print(df)
df=pd.read_sql("select * from orders",conn)
print(df)
df=pd.read_sql("select * from customers",conn)
print(df)
conn.close()