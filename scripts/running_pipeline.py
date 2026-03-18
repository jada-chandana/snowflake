import sqlite3
import pandas as pd

DB_PATH = "C:/Users/user/Desktop/data/ecommerce-data-pipeline/ecommerce.db"

conn = sqlite3.connect(DB_PATH)


# Total revenue
df1 = pd.read_sql("SELECT SUM(total_price) AS total_revenue FROM sales", conn)
print(df1)

# Top customers
df2 = pd.read_sql("""
SELECT name, SUM(total_price) as revenue
FROM sales
GROUP BY name
ORDER BY revenue DESC
""", conn)
print(df2)

# Top products
df3 = pd.read_sql("""
SELECT product_name, SUM(quantity) as total_sold
FROM sales
GROUP BY product_name
ORDER BY total_sold DESC
""", conn)
print(df3)

conn.close()