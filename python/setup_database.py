#%%
import duckdb
con = duckdb.connect("database/supply_chain.duckdb")
# %%
con.execute (''' 
    CREATE TABLE staging_supply_chain AS
    SELECT  * FROM read_csv_auto('data/processed/cleaned_supply_chain.csv')
''')
# %%
print(con.execute('''
    SELECT COUNT(*) FROM staging_supply_chain
''').fetchall())
# %%
print(con.execute('''
    DESCRIBE staging_supply_chain
''').df())
# %%
print(con.execute('''
	SUMMARIZE staging_supply_chain
''').df()[['column_name','null_percentage']])
# %%
print(con.execute('''
    SELECT COUNT(*)
    FROM (
        SELECT DISTINCT *
        FROM staging_supply_chain
    ) AS unique_records;
''').fetchall())
# %%
print(con.execute('''
    SELECT order_id, COUNT(DISTINCT actual_ship_days) AS distinct_ship_days
    FROM staging_supply_chain
    GROUP BY order_ID
    HAVING distinct_ship_days > 1
''').df())
# %%
print(con.execute('''
    SELECT order_id, COUNT(DISTINCT scheduled_ship_days) AS distinct_expected
    FROM staging_supply_chain
    GROUP BY order_ID
    HAVING distinct_expected > 1
''').df())
# %%
print(con.execute('''
    SELECT order_id, COUNT(DISTINCT delivery_status) AS distinct_delivery_status
    FROM staging_supply_chain
    GROUP BY order_ID
    HAVING distinct_delivery_status > 1
''').df())
# %%
print(con.execute('''
    DESCRIBE staging_supply_chain
''').df()[['column_name', 'column_type']])
# %%
print(con.execute('''
    SELECT product_id, COUNT(DISTINCT product_price) AS distinct_prices
    FROM staging_supply_chain
    GROUP BY product_id
    HAVING distinct_prices > 1
''').df())
# %%
print(con.execute('''
    SELECT COUNT(*) AS total_records,
           COUNT(DISTINCT order_item_id) AS distinct_order_item_ids
    FROM staging_supply_chain
''').df())
# %%
print(con.execute('''
	SELECT order_id, COUNT(DISTINCT customer_id) AS distinct_customer
	FROM staging_supply_chain
	GROUP BY order_id
	HAVING distinct_customer > 1
''').df())
# %%
print(con.execute('''
    SELECT order_id, COUNT(DISTINCT ship_mode) AS distinct_mode,
    COUNT(DISTINCT order_status) AS distinct_order_status,
    COUNT(DISTINCT payment_type) AS distinct_payment,
    COUNT(DISTINCT order_date) AS distinct_order_date,
    COUNT(DISTINCT ship_date) AS distinct_ship_date,
    COUNT(DISTINCT market) AS distinct_market,
    COUNT(DISTINCT order_country) AS distinct_order_country,
    COUNT(DISTINCT order_region) AS distinct_region,
    COUNT(DISTINCT order_state) AS distinct_state,
    COUNT(DISTINCT order_city) AS distinct_city
    FROM staging_supply_chain
    GROUP BY order_id
    HAVING distinct_mode > 1
    OR distinct_order_status > 1
    OR distinct_payment > 1 
    OR distinct_order_date > 1
    OR distinct_ship_date > 1
    OR distinct_market > 1
    OR distinct_order_country > 1
    OR distinct_region > 1
    OR distinct_state > 1
    OR distinct_city > 1
''').df())
# %%
print(con.execute('''
    SELECT product_id, COUNT(DISTINCT product_name) AS distinct_prod_name,
    COUNT(DISTINCT category_id) AS distinct_cat_id,
    COUNT(DISTINCT category_name) AS distinct_cat_name,
    COUNT(DISTINCT department_id) AS distinct_dep_id,
    COUNT(DISTINCT department_name) AS distinct_dept_name
    FROM staging_supply_chain
    GROUP BY product_id
    HAVING distinct_prod_name > 1
     OR distinct_cat_id >1
     OR distinct_cat_name >1
     OR distinct_dep_id >1
     OR distinct_dept_name >1
''').df())
# %%
print(con.execute('''
    SELECT customer_id, COUNT(DISTINCT customer_segment) AS distinct_customer_seg
    FROM staging_supply_chain
    GROUP BY customer_id
    HAVING distinct_customer_seg > 1
    ''').df())
# %%
print(con.execute('''
    DESCRIBE staging_supply_chain
''').df().to_string())
# %%
con.execute('''CREATE TABLE dim_customer(
    customer_id BIGINT PRIMARY KEY,
    customer_segment VARCHAR NOT NULL
)
''')

# %%
con.execute('''
	INSERT INTO dim_customer (customer_id,customer_segment)
	SELECT DISTINCT customer_id,customer_segment
	FROM staging_supply_chain
''')
# %%
print(con.execute('''
    SELECT COUNT(DISTINCT customer_id)
    FROM staging_supply_chain
''').df())
# %%
print(con.execute('''
    SELECT COUNT(*)
    FROM dim_customer
''').df())
# %%
con.execute('''
    CREATE TABLE dim_product (
    product_id BIGINT PRIMARY KEY,
    product_name VARCHAR NOT NULL,
    product_price DOUBLE NOT NULL,
    category_id BIGINT NOT NULL,
    category_name VARCHAR NOT NULL,
    department_id BIGINT NOT NULL,
    department_name VARCHAR NOT NULL
)''')
# %%
con.execute('''
    INSERT INTO dim_product (product_id, product_name,product_price, category_id, category_name, department_id, department_name)
    SELECT DISTINCT product_id, product_name,product_price, category_id, category_name, department_id, department_name
    FROM staging_supply_chain
''')
# %%
print(con.execute('''
    SELECT COUNT(DISTINCT product_id)
    FROM staging_supply_chain
''').df())
# %%
print(con.execute('''
    SELECT COUNT(*)
    FROM dim_product
''').df())
# %%
con.execute('''
    CREATE TABLE dim_payment(
    payment_id BIGINT PRIMARY KEY,
    payment_type VARCHAR NOT NULL UNIQUE)
''')
# %%
print(con.execute('''
    SELECT DISTINCT payment_type
    FROM staging_supply_chain
''').df())
# %%
print(con.execute( '''
	SELECT ROW_NUMBER() OVER (ORDER BY payment_type) AS payment_id, payment_type
    FROM (
	SELECT DISTINCT payment_type
	FROM staging_supply_chain
)
''').df())
# %%
con.execute('''
	INSERT INTO dim_payment (payment_id, payment_type)
	SELECT ROW_NUMBER() OVER (ORDER BY payment_type) AS payment_id, payment_type
	FROM (
	SELECT DISTINCT payment_type
	FROM staging_supply_chain
	)
''')
# %%
print(con.execute('''
    SELECT *
    FROM dim_payment
    ORDER BY payment_id
''').df())
# %%
con.execute('''
    CREATE TABLE dim_fulfilment (
    fulfilment_id BIGINT PRIMARY KEY,
    delivery_status VARCHAR NOT NULL,
    ship_mode VARCHAR NOT NULL,
    order_status VARCHAR NOT NULL,
    UNIQUE(delivery_status,ship_mode,order_status)
    )
    ''')
# %%
con.execute('''
	INSERT INTO dim_fulfilment (fulfilment_id, delivery_status, ship_mode, order_status)
	SELECT ROW_NUMBER() OVER (ORDER BY delivery_status, ship_mode, order_status) AS fulfilment_id, delivery_status, ship_mode, order_status
	FROM (
		SELECT DISTINCT delivery_status, ship_mode, order_status
		FROM staging_supply_chain
	)
''') 

# %%
print(con.execute('''
	SELECT COUNT(*)
	FROM (SELECT DISTINCT delivery_status, ship_mode, order_status
		FROM staging_supply_chain)
''').df())
# %%
print(con.execute('''
	SELECT COUNT(*) 
	FROM dim_fulfilment
''').df())
# %%
con.execute('''
    CREATE TABLE dim_order_location (
    location_id BIGINT PRIMARY KEY,
    market VARCHAR NOT NULL,
    order_country VARCHAR NOT NULL,
    order_region VARCHAR NOT NULL,
    order_state VARCHAR NOT NULL,
    order_city VARCHAR NOT NULL,
    UNIQUE(market, order_country, order_region, order_state, order_city)
    )
    ''')
# %%
con.execute('''
	INSERT INTO dim_order_location (location_id, market, order_country, order_region, order_state, order_city)
	SELECT ROW_NUMBER() OVER (ORDER BY market, order_country, order_region, order_state, order_city) AS location_id, market, order_country, order_region, order_state, order_city
	FROM (
		SELECT DISTINCT market, order_country, order_region, order_state, order_city
		FROM staging_supply_chain)
''')
# %%
print(con.execute('''
	SELECT COUNT(*)
	FROM (
	SELECT DISTINCT market, order_country, order_region, order_state, order_city
	FROM staging_supply_chain)
''').df())
# %%
print(con.execute('''
	SELECT COUNT(*)
	FROM dim_order_location
''').df())
# %%
con.execute('''
	CREATE TABLE dim_dates(
	date_id BIGINT PRIMARY KEY,
	full_date DATE NOT NULL UNIQUE,
	week_number INTEGER NOT NULL,
	week_year INTEGER NOT NULL,
	month INTEGER NOT NULL,
	quarter INTEGER NOT NULL,
	year INTEGER NOT NULL)
''')
# %%
print(con.execute('''
	SELECT MIN(order_date) AS min_order_date, MAX(order_date) AS max_order_date, MIN(ship_date) AS min_ship_date ,MAX(ship_date) AS max_ship_date
	FROM staging_supply_chain
''').df())
# %%
print(con.execute('''
	SELECT CAST(STRFTIME(full_date,'%Y%m%d') AS BIGINT) AS date_id, full_date,
		WEEK(full_date) AS week_number,
		ISOYEAR(full_date) AS week_year,
		MONTH(full_date) AS month,
		QUARTER(full_date) AS quarter,
		YEAR(full_date) AS year
	FROM( SELECT CAST(generate_series AS DATE) AS full_date
	    FROM GENERATE_SERIES(
		    DATE '2015-01-01',
	        DATE '2018-02-06',
	        INTERVAL 1 DAY
	    )
	)
''').df())
# %%
con.execute('''
    INSERT INTO dim_dates(date_id,full_date,week_number,week_year, month, quarter, year)
        SELECT CAST(STRFTIME(full_date,'%Y%m%d') AS BIGINT) AS date_id, full_date,
                WEEK(full_date) AS week_number,
                ISOYEAR(full_date) AS week_year,
                MONTH(full_date) AS month,
                QUARTER(full_date) AS quarter,
                YEAR(full_date) AS year
            FROM( SELECT CAST(generate_series AS DATE) AS full_date
                FROM GENERATE_SERIES(
                    DATE '2015-01-01',
                    DATE '2018-02-06',
                    INTERVAL 1 DAY
                )
            )
''')
# %%
print(con.execute('''
	SELECT COUNT(*), MIN(full_date), MAX(full_date)
	FROM dim_dates
''').df())
# %%
con.execute('''
    CREATE TABLE order_fact (
    order_id BIGINT PRIMARY KEY,
    customer_id BIGINT NOT NULL REFERENCES dim_customer(customer_id),
    fulfilment_id BIGINT NOT NULL REFERENCES dim_fulfilment(fulfilment_id),
    payment_id BIGINT NOT NULL REFERENCES dim_payment(payment_id),
    location_id BIGINT NOT NULL REFERENCES dim_order_location(location_id),
    order_date_id BIGINT NOT NULL REFERENCES dim_dates(date_id),
    ship_date_id BIGINT NOT NULL REFERENCES dim_dates(date_id),
    actual_ship_days BIGINT NOT NULL,
    scheduled_ship_days BIGINT NOT NULL)
''')
# %%
print(con.execute('''
SELECT DISTINCT s.order_id, s.customer_id, s.actual_ship_days, s.scheduled_ship_days, 
f.fulfilment_id, 
p.payment_id,
ol.location_id,
od.date_id AS order_date_id,
sd.date_id AS ship_date_id
FROM staging_supply_chain AS s
INNER JOIN dim_fulfilment AS f
ON s.delivery_status = f.delivery_status 
AND s.ship_mode = f.ship_mode
AND s.order_status = f.order_status
INNER JOIN dim_payment AS p
ON s.payment_type = p.payment_type
INNER JOIN dim_order_location AS ol
ON s.market=ol.market
AND s.order_country = ol.order_country
AND s.order_region = ol.order_region
AND s.order_state = ol.order_state
AND s.order_city = ol.order_city
INNER JOIN dim_dates AS od
ON CAST(s.order_date AS DATE) = od.full_date
INNER JOIN dim_dates AS sd
ON CAST(s.ship_date AS DATE)=sd.full_date
''').df())
# %%
con.execute('''
INSERT INTO order_fact ( order_id, customer_id, actual_ship_days, scheduled_ship_days, fulfilment_id, payment_id, location_id, order_date_id, ship_date_id)  
SELECT DISTINCT s.order_id, s.customer_id, s.actual_ship_days, s.scheduled_ship_days, 
f.fulfilment_id, 
p.payment_id,
ol.location_id,
od.date_id AS order_date_id,
sd.date_id AS ship_date_id
FROM staging_supply_chain AS s
INNER JOIN dim_fulfilment AS f
ON s.delivery_status = f.delivery_status 
AND s.ship_mode = f.ship_mode
AND s.order_status = f.order_status
INNER JOIN dim_payment AS p
ON s.payment_type = p.payment_type
INNER JOIN dim_order_location AS ol
ON s.market=ol.market
AND s.order_country = ol.order_country
AND s.order_region = ol.order_region
AND s.order_state = ol.order_state
AND s.order_city = ol.order_city
INNER JOIN dim_dates AS od
ON CAST(s.order_date AS DATE) = od.full_date
INNER JOIN dim_dates AS sd
ON CAST(s.ship_date AS DATE)=sd.full_date
''')
# %%
print(con.execute('''
SELECT COUNT(*), COUNT(DISTINCT order_id)
FROM order_fact
''').df())
# %%
print(con.execute('''
SELECT DISTINCT s.order_id 
FROM staging_supply_chain AS s
LEFT JOIN order_fact AS o
ON s.order_id = o.order_id
WHERE o.order_id IS NULL 
''').df())
# %%
con.execute('''
	CREATE TABLE order_item_fact (
	order_item_id BIGINT PRIMARY KEY,
	order_id BIGINT NOT NULL,
	product_id BIGINT NOT NULL REFERENCES dim_product(product_id),
	customer_id BIGINT NOT NULL REFERENCES dim_customer(customer_id),
	fulfilment_id BIGINT NOT NULL REFERENCES dim_fulfilment(fulfilment_id),
	order_date_id BIGINT NOT NULL REFERENCES dim_dates(date_id),
	discount DOUBLE NOT NULL,
	discount_rate DOUBLE NOT NULL,
	profit_ratio DOUBLE NOT NULL,
	order_quantity BIGINT NOT NULL,
	gross_sales DOUBLE NOT NULL,
	net_sales DOUBLE NOT NULL,
	profit DOUBLE NOT NULL)
''')
# %%
con.execute('''
INSERT INTO order_item_fact (order_item_id, order_id, product_id, customer_id, discount, discount_rate, profit_ratio, order_quantity, gross_sales, net_sales, profit,
fulfilment_id,order_date_id)
SELECT s.order_item_id, s.order_id, s.product_id, s.customer_id, s.discount, s.discount_rate, s.profit_ratio, s.order_quantity, s.gross_sales, s.net_sales, s.profit,
f.fulfilment_id,
od.date_id AS order_date_id
FROM staging_supply_chain AS s
INNER JOIN dim_fulfilment AS f
ON s.delivery_status = f.delivery_status AND s.ship_mode = f.ship_mode AND s.order_status = f.order_status
INNER JOIN dim_dates AS od
ON CAST(s.order_date AS DATE) = od.full_date
''')
# %%
print(con.execute('''
SELECT COUNT(*) AS total_rows, COUNT(DISTINCT order_item_id) AS distinct_order_item_id, COUNT(DISTINCT order_id) AS distinct_order_id
FROM order_item_fact ''').df())
# %%
print(con.execute('''
SELECT DISTINCT s.order_item_id
FROM staging_supply_chain AS s
LEFT JOIN order_item_fact AS o
ON s.order_item_id = o.order_item_id
WHERE o.order_item_id IS NULL
''').df())
# %%
print(con.execute('''
SELECT SUM(gross_sales), SUM(net_sales), SUM(profit), SUM(discount), SUM(order_quantity)
FROM staging_supply_chain
''').df().to_string(index=False))
# %%
print(con.execute('''
	SELECT SUM(actual_ship_days), SUM(scheduled_ship_days)
	FROM (
		SELECT DISTINCT order_id, actual_ship_days, scheduled_ship_days
		FROM staging_supply_chain
	) AS unique_orders
''').df())
# %%
print(con.execute('''
	SELECT SUM(actual_ship_days) AS total_actual_shipping_days, SUM(scheduled_ship_days) AS total_expected_shipping_days
	FROM order_fact
''').df())
# %%
print(con.execute('''
SELECT
    (SELECT SUM(gross_sales) FROM staging_supply_chain) - (SELECT SUM(gross_sales) FROM order_item_fact) 
    AS gross_sales_difference,
    
    (SELECT SUM(net_sales) FROM staging_supply_chain) - (SELECT SUM(net_sales) FROM order_item_fact)
    AS net_sales_difference,

    (SELECT SUM(profit) FROM staging_supply_chain) - (SELECT SUM(profit) FROM order_item_fact)
    AS profit_difference,

    (SELECT SUM(discount) FROM staging_supply_chain) - (SELECT SUM(discount) FROM order_item_fact)
    AS discount_difference,

    (SELECT SUM(order_quantity) FROM staging_supply_chain) - (SELECT SUM(order_quantity) FROM order_item_fact)
    AS order_quantity_difference
    ''').df().to_string(index=False))


# %%
