import pandas as pd
df = pd.read_csv("data/raw/DataCoSupplyChainDataset.csv", encoding="latin-1")
print(df.shape)

df.info(show_counts=True)
print(df.isna().sum())
missing=df.isna().sum()
print(missing[missing>0])
valid_zip=df[df["Order Zipcode"].notna()]
print(valid_zip["Order Country"].value_counts())
print(df["Order Country"].value_counts())
print(df.duplicated().sum())
print(df["Order Id"].nunique())
print(df["Order Item Id"].nunique())

df["order date (DateOrders)"] = pd.to_datetime(df["order date (DateOrders)"])
df["shipping date (DateOrders)"] = pd.to_datetime(df["shipping date (DateOrders)"])

print(df["order date (DateOrders)"].min())
print(df["order date (DateOrders)"].max())
print(df["shipping date (DateOrders)"].min())
print(df["shipping date (DateOrders)"].max())

print(df["order date (DateOrders)"].dt.year.value_counts())

print(df["order date (DateOrders)"].dt.to_period("M").value_counts().sort_index())

month=month=df["order date (DateOrders)"].dt.to_period("M")
print(df.groupby(month)["Order Id"].nunique())

monthly_items = month.value_counts().sort_index()
monthly_orders = df.groupby(month)["Order Id"].nunique()

avg_items = monthly_items / monthly_orders
print(avg_items)

recent_orders = df[month >= "2017-10"]
print(recent_orders.groupby("Order Id").size().value_counts())

early_orders = df[month < "2017-10"]
print(early_orders.groupby("Order Id").size().value_counts())

first_quart=df["Days for shipping (real)"].quantile(0.25)
print("First Quartile:", first_quart )
third_quart=df["Days for shipping (real)"].quantile(0.75)
print("Third Quartile:", third_quart)
max_outlier=third_quart+1.5*(third_quart-first_quart)
print("Upper Bound:", max_outlier)
ship_outlier=(df[df["Days for shipping (real)"] > max_outlier])
print("Minimum Days for Shipping",df["Days for shipping (real)"].min())
if ship_outlier.empty:
    print("No upper shipping duration outliers found")
else:
    print(ship_outlier)

print(df[["Days for shipment (scheduled)","Sales per customer", "Order Item Discount Rate", "Order Item Product Price",
          "Order Item Quantity", "Order Item Total"]].describe().T)

print(df["Sales per customer"].equals(df["Order Item Total"]))

early_shipping= df[df["shipping date (DateOrders)"] < df["order date (DateOrders)"]]
if early_shipping.empty:
    print("No products were shipped before being ordered")
else:
    print(early_shipping)

print(df["Product Status"].unique())