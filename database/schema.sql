CREATE TABLE customers (
customer_id INT PRIMARY KEY,
country TEXT,
income FLOAT,
education TEXT,
marital_status TEXT,
recency INT
);

CREATE TABLE products (
product_id TEXT PRIMARY KEY,
description TEXT
);

CREATE TABLE transactions (
transaction_id SERIAL PRIMARY KEY,
invoice_no TEXT,
customer_id INT,
product_id TEXT,
quantity INT,
unit_price FLOAT,
invoice_date TIMESTAMP,
total_amount FLOAT
);

CREATE TABLE marketing_campaign (
campaign_id SERIAL PRIMARY KEY,
customer_id INT,
accepted_cmp1 INT,
accepted_cmp2 INT,
accepted_cmp3 INT,
accepted_cmp4 INT,
accepted_cmp5 INT,
response INT
);