import pandas as pd
import sqlite3
DB_PATH = "C:/Users/user/Desktop/data/ecommerce-data-pipeline/ecommerce.db"

customers = pd.read_csv("../raw/customers.csv")
orders = pd.read_csv("../raw/orders.csv")
products = pd.read_csv("../raw/products.csv")

df = orders.merge(customers, on="customer_id") \
           .merge(products, on="product_id")

df["total_price"] = df["quantity"] * df["price"]


conn = sqlite3.connect(DB_PATH)

df.to_sql("sales", conn, if_exists="append", index=False)
conn.close()


print("load successfully")

print("Customers rows:", len(customers))
print("Orders rows:", len(orders))
print("Products rows:", len(products))