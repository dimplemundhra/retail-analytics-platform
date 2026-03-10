import pandas as pd
df=pd.read_csv("data/online_retail.csv")
df=df.dropna(subset=["CustomerID"])
df["total_amount"] = df["Quantity"] * df["UnitPrice"]
print(df.head())
df.to_csv("data/clean_retail.csv",index=False)
