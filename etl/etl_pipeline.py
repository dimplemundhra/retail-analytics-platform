import os
import pandas as pd
import psycopg2

# connect to postgres
conn = psycopg2.connect(
    host="localhost",
    database="retail_analytics",
    user="postgres",
    password="123456"
)

cursor = conn.cursor()

base_dir = os.path.dirname(os.path.dirname(__file__))
file_path = os.path.join(base_dir, "data", "online_retail.csv")

# load dataset
retail = pd.read_csv(file_path)

# data cleaning
retail = retail.dropna(subset=["CustomerID"])
retail["total_amount"] = retail["Quantity"] * retail["UnitPrice"]

# insert into database
for _, row in retail.iterrows():

    cursor.execute("""
    INSERT INTO transactions
    (invoice_no,customer_id,product_id,quantity,unit_price,invoice_date,total_amount)
    VALUES (%s,%s,%s,%s,%s,%s,%s)
    """,
    (
        row["InvoiceNo"],
        int(row["CustomerID"]),
        row["StockCode"],
        int(row["Quantity"]),
        float(row["UnitPrice"]),
        row["InvoiceDate"],
        float(row["total_amount"])
    ))

conn.commit()
cursor.close()
conn.close()