import pandas as pd

customers = pd.read_csv("../raw/customers.csv")
orders = pd.read_csv("../raw/orders.csv")
products = pd.read_csv("../raw/products.csv")

df = orders.merge(customers, on="customer_id") \
           .merge(products, on="product_id")

df["total_price"] = df["quantity"] * df["price"]

print("transformmed")