import snowflake.connector
import pandas as pd

conn = snowflake.connector.connect(
    user="Chandu",
    password="Chandu@9390554505",
    account="SPLGNEW-VM80694"
)

cur = conn.cursor()

cur.execute("USE DATABASE CDC_DB")
cur.execute("USE SCHEMA CDC_SCHEMA")

df = pd.read_csv("orders_data.csv")

for i,row in df.iterrows():

    query=f"""
    INSERT INTO ORDERS VALUES
    ({row['order_id']},
    '{row['customer_name']}',
    {row['amount']},
    '{row['updated_at']}')
    """

    cur.execute(query)

print("Data loaded into Snowflake")