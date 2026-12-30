# %%
import duckdb
con = duckdb.connect("database/supply_chain.duckdb", read_only=True)
# %%
con.execute('''
    COPY dim_customer TO 'data/power_bi/dim_customer.csv'
    (HEADER, DELIMITER ',')
''')
# %%
tables=[
    "dim_customer",
    "dim_product",
    "dim_payment",
    "dim_fulfilment",
    "dim_order_location",
    "dim_dates",
    "order_fact",
    "order_item_fact"
]

for table in tables:
    con.execute(f'''
    COPY {table} TO 'data/power_bi/{table}.csv'
    (HEADER, DELIMITER ',')
''')

# %%
for table in tables:
    print(table)
    print(con.execute(f'''
    SELECT COUNT(*)
    FROM read_csv_auto('data/power_bi/{table}.csv')
''').df())
# %%
