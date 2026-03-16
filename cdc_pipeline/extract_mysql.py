import pymysql
import pandas as pd

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="root",
    database="salesdb"
)

query="SELECT * FROM orders"

df=pd.read_sql(query,conn)

df.to_csv("orders_data.csv",index=False)

print("Data extracted from MySQL")