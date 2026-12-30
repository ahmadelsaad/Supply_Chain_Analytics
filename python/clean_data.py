#%%
import pandas as pd
df = pd.read_csv("data/raw/DataCoSupplyChainDataset.csv", encoding="latin-1")

#%%
print(df.shape)

# %%
print(df["Product Status"].unique())
# %%
print(df["Order Customer Id"].equals(df["Customer Id"]))
# %%
print(df["Product Category Id"].equals(df["Category Id"]))
# %%
print(df["Order Item Cardprod Id"].equals(df["Product Card Id"]))
# %%
print(df["Benefit per order"].equals(df["Order Profit Per Order"]))
# %%
print(df["Product Price"].equals(df["Order Item Product Price"]))
# %%
df["Delivery Status"] == "Late delivery"
(df["Delivery Status"] == "Late delivery").astype(int)

# %%
print(df["Late_delivery_risk"].equals((df["Delivery Status"] == "Late delivery").astype(int)))
# %%
df=df.drop(columns=["Sales per customer", "Late_delivery_risk", "Customer City", "Customer Country", "Customer Email", "Customer Fname", "Customer Lname", "Customer Password", "Customer State", "Customer Street", "Customer Zipcode"])
df=df.drop(columns=["Latitude", "Longitude", "Order Zipcode", "Product Description", "Product Image", "Product Status"])
df=df.drop(columns=["Order Customer Id", "Product Category Id", "Order Item Cardprod Id", "Order Item Product Price", "Benefit per order"])
# %%
print(df.shape)
# %%
df.info(show_counts=True)
missing = df.isna().sum()
print(missing[missing > 0])
# %%
df["order date (DateOrders)"] = pd.to_datetime(df["order date (DateOrders)"])
df["shipping date (DateOrders)"] = pd.to_datetime(df["shipping date (DateOrders)"])
# %%
print(df[["order date (DateOrders)", "shipping date (DateOrders)"]].dtypes)
# %%
print(df["Order Country"].unique().tolist())
# %%
country_translation = {
    "Japón": "Japan",
    "Corea del Sur": "South Korea",
    "Singapur": "Singapore",
    "Turquía": "Turkey",
    "Estados Unidos": "United States",
    "República Democrática del Congo": "Democratic Republic of the Congo",
    "Marruecos": "Morocco",
    "Alemania": "Germany",
    "Francia": "France",
    "Países Bajos": "Netherlands",
    "Reino Unido": "United Kingdom",
    "Panamá": "Panama",
    "República Dominicana": "Dominican Republic",
    "Brasil": "Brazil",
    "México": "Mexico",
    "Perú": "Peru",
    "Sudán": "Sudan",
    "Costa de Marfil": "Ivory Coast",
    "Egipto": "Egypt",
    "Italia": "Italy",
    "España": "Spain",
    "Suecia": "Sweden",
    "Argelia": "Algeria",
    "Níger": "Niger",
    "SudAfrica": "South Africa",
    "Mozambique": "Mozambique",
    "Ruanda": "Rwanda",
    "Nueva Zelanda": "New Zealand",
    "Bangladés": "Bangladesh",
    "Tailandia": "Thailand",
    "Irak": "Iraq",
    "Arabia Saudí": "Saudi Arabia",
    "Filipinas": "Philippines",
    "Kazajistán": "Kazakhstan",
    "Irán": "Iran",
    "Myanmar (Birmania)": "Myanmar",
    "Uzbekistán": "Uzbekistan",
    "Benín": "Benin",
    "Camerún": "Cameroon",
    "Kenia": "Kenya",
    "Ucrania": "Ukraine",
    "Polonia": "Poland",
    "Rumania": "Romania",
    "Trinidad y Tobago": "Trinidad and Tobago",
    "Afganistán": "Afghanistan",
    "Pakistán": "Pakistan",
    "Malasia": "Malaysia",
    "Finlandia": "Finland",
    "Rusia": "Russia",
    "Irlanda": "Ireland",
    "Noruega": "Norway",
    "Eslovaquia": "Slovakia",
    "Bélgica": "Belgium",
    "Etiopía": "Ethiopia",
    "Kirguistán": "Kyrgyzstan",
    "Emiratos Árabes Unidos": "United Arab Emirates",
    "Camboya": "Cambodia",
    "Lesoto": "Lesotho",
    "Lituania": "Lithuania",
    "Suiza": "Switzerland",
    "Hungría": "Hungary",
    "Dinamarca": "Denmark",
    "Haití": "Haiti",
    "Bielorrusia": "Belarus",
    "Croacia": "Croatia",
    "Baréin": "Bahrain",
    "Macedonia": "North Macedonia",
    "República Checa": "Czech Republic",
    "Zimbabue": "Zimbabwe",
    "Libia": "Libya",
    "Tayikistán": "Tajikistan",
    "Siria": "Syria",
    "Guadalupe": "Guadeloupe",
    "Papúa Nueva Guinea": "Papua New Guinea",
    "Azerbaiyán": "Azerbaijan",
    "Turkmenistán": "Turkmenistan",
    "Jordania": "Jordan",
    "Martinica": "Martinique",
    "Moldavia": "Moldova",
    "República del Congo": "Republic of the Congo",
    "Bosnia y Herzegovina": "Bosnia and Herzegovina",
    "Omán": "Oman",
    "Túnez": "Tunisia",
    "Yibuti": "Djibouti",
    "Gabón": "Gabon",
    "Sudán del Sur": "South Sudan",
    "Luxemburgo": "Luxembourg",
    "Grecia": "Greece",
    "Suazilandia": "Eswatini",
    "Guayana Francesa": "French Guiana",
    "República Centroafricana": "Central African Republic",
    "Taiwán": "Taiwan",
    "Líbano": "Lebanon",
    "Chipre": "Cyprus",
    "Surinam": "Suriname",
    "Belice": "Belize",
    "Eslovenia": "Slovenia",
    "República de Gambia": "Gambia",
    "Botsuana": "Botswana",
    "Guinea Ecuatorial": "Equatorial Guinea",
    "Bután": "Bhutan",
    "Sáhara Occidental": "Western Sahara",
    "Sierra Leona": "Sierra Leone"
}

# %%
df["Order Country"] = df["Order Country"].replace(country_translation)
# %%
print(df["Order Country"].unique().tolist())
# %%
print(df["Order Country"].nunique())
# %%
print(df["Order Country"].isna().sum())
# %%
print(df["Order Country"].shape)
# %%
print(df.columns.tolist())
# %%
# %%
column_names = {
    "Type": "payment_type",
    "Days for shipping (real)": "actual_ship_days",
    "Days for shipment (scheduled)": "scheduled_ship_days",
    "Delivery Status": "delivery_status",
    "Category Id": "category_id",
    "Category Name": "category_name",
    "Customer Id": "customer_id",
    "Customer Segment": "customer_segment",
    "Department Id": "department_id",
    "Department Name": "department_name",
    "Market": "market",
    "Order City": "order_city",
    "Order Country": "order_country",
    "order date (DateOrders)": "order_date",
    "Order Id": "order_id",
    "Order Item Discount": "discount",
    "Order Item Discount Rate": "discount_rate",
    "Order Item Id": "order_item_id",
    "Order Item Profit Ratio": "profit_ratio",
    "Order Item Quantity": "order_quantity",
    "Sales": "gross_sales",
    "Order Item Total": "net_sales",
    "Order Profit Per Order": "profit",
    "Order Region": "order_region",
    "Order State": "order_state",
    "Order Status": "order_status",
    "Product Card Id": "product_id",
    "Product Name": "product_name",
    "Product Price": "product_price",
    "shipping date (DateOrders)": "ship_date",
    "Shipping Mode": "ship_mode"
}
# %%
df = df.rename(columns=column_names)
# %%
print(df.columns.tolist())
# %%
print(df.shape)
# %%
print(df.isna().sum().sum())
# %%
print(df.duplicated().sum())
# %%
print(df["order_id"].nunique())
# %%
print(df['order_item_id'].nunique())
# %%
print(df["order_country"].nunique())
# %%
df.to_csv("data/processed/cleaned_supply_chain.csv", index=False)
# %%
