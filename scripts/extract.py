import pandas as pd

customers = pd.read_csv("../raw/customers.csv")
orders = pd.read_csv("../raw/orders.csv")
products = pd.read_csv("../raw/products.csv")
print("extracted successfully")