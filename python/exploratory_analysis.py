#%%
import duckdb
con = duckdb.connect("database/supply_chain.duckdb", read_only=True)
# %%
print(con.execute('''
    SELECT SUM(net_sales) AS total_net_sales, SUM(profit) AS total_profit, COUNT(DISTINCT order_id) AS total_orders, SUM(order_quantity) AS total_units_sold,
    SUM(profit)/ SUM(net_sales)*100 AS profit_margin, SUM(net_sales)/COUNT(DISTINCT order_id) AS average_order_value
    FROM order_item_fact
    ''').df())
# %%
print(con.execute('''
SELECT COUNT(*) FILTER (WHERE delivery_status = 'Late delivery') AS total_late_deliveries,
COUNT(*) FILTER (WHERE delivery_status = 'Late delivery')/ COUNT(*) FILTER (WHERE delivery_status <> 'Shipping canceled')*100 AS late_delivery_rate,
COUNT(*) FILTER (WHERE delivery_status = 'Shipping canceled') AS total_canceled_shipments,
COUNT(*) FILTER (WHERE delivery_status = 'Shipping canceled')/ COUNT(*)*100 AS shipping_cancellation_rate,
AVG(actual_ship_days) FILTER (WHERE delivery_status <> 'Shipping canceled') AS average_actual_shipping_days,
AVG(scheduled_ship_days) FILTER (WHERE delivery_status <> 'Shipping canceled') AS average_scheduled_shipping_days,
AVG(actual_ship_days) FILTER (WHERE delivery_status <> 'Shipping canceled')
-
AVG(scheduled_ship_days) FILTER (WHERE delivery_status <> 'Shipping canceled') AS average_shipping_delay
FROM order_fact AS o
INNER JOIN dim_fulfilment AS f
ON o.fulfilment_id = f.fulfilment_id
''').df().to_string(index=False))
#%%
print(con.execute('''
    SELECT ship_mode, COUNT(order_id) AS total_non_canceled_ship,
    COUNT(order_id) FILTER (WHERE delivery_status = 'Late delivery') AS total_late_delivery,
    COUNT(order_id) FILTER (WHERE delivery_status = 'Late delivery')/COUNT(order_id)*100 AS late_delivery_rate,
    AVG(scheduled_ship_days) AS avg_scheduled_ship_days,
    AVG(actual_ship_days) AS avg_actual_ship_days,
    AVG(actual_ship_days - scheduled_ship_days) AS avg_shipping_variance
    FROM order_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    WHERE delivery_status <> 'Shipping canceled'
    GROUP BY ship_mode
    ''').df())
# %%
print(con.execute('''
    SELECT ship_mode, scheduled_ship_days, actual_ship_days, actual_ship_days-scheduled_ship_days AS shipping_variance, COUNT(order_id) AS shipping_count
    FROM order_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    WHERE f.delivery_status <> 'Shipping canceled'
    GROUP BY ship_mode, scheduled_ship_days, actual_ship_days
''').df())
# %%
print(con.execute('''
    SELECT d.year, COUNT(order_id) AS total_orders,
    COUNT(order_id) FILTER (WHERE delivery_status <> 'Shipping canceled') AS total_noncanceled_orders,
    COUNT(order_id) FILTER (WHERE delivery_status = 'Late delivery') AS total_late_deliveries,
    COUNT(order_id) FILTER (WHERE delivery_status = 'Late delivery')/ COUNT(order_id) FILTER (WHERE delivery_status <> 'Shipping canceled')*100 AS late_delivery_rate,
    COUNT(order_id) FILTER (WHERE delivery_status = 'Shipping canceled') AS total_canceled_shipments,
    COUNT(order_id) FILTER (WHERE delivery_status = 'Shipping canceled')/COUNT(order_id)*100 AS shipping_cancelation_rate,
    AVG(actual_ship_days) FILTER (WHERE delivery_status <> 'Shipping canceled') AS avg_actual_ship_days,
    AVG(scheduled_ship_days) FILTER (WHERE delivery_status <> 'Shipping canceled') AS avg_scheduled_ship_days,
    AVG(actual_ship_days-scheduled_ship_days) FILTER (WHERE delivery_status <> 'Shipping canceled') AS avg_ship_variance
    FROM order_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_dates AS d
    ON o.ship_date_id = d.date_id
    WHERE d.year BETWEEN 2015 AND 2017
    GROUP BY d.year
    ORDER BY d.year 
    ''').df().to_string(index=False))

# %%
print(con.execute('''
    SELECT d.year, d.quarter, COUNT(order_id) AS total_orders,
    COUNT(order_id) FILTER (WHERE delivery_status <> 'Shipping canceled') AS total_noncanceled_orders,
    COUNT(order_id) FILTER (WHERE delivery_status = 'Late delivery') AS total_late_deliveries,
    COUNT(order_id) FILTER (WHERE delivery_status = 'Late delivery')/ COUNT(order_id) FILTER (WHERE delivery_status <> 'Shipping canceled')*100 AS late_delivery_rate,
    COUNT(order_id) FILTER (WHERE delivery_status = 'Shipping canceled') AS total_canceled_shipments,
    COUNT(order_id) FILTER (WHERE delivery_status = 'Shipping canceled')/COUNT(order_id)*100 AS shipping_cancelation_rate,
    AVG(actual_ship_days) FILTER (WHERE delivery_status <> 'Shipping canceled') AS avg_actual_ship_days,
    AVG(scheduled_ship_days) FILTER (WHERE delivery_status <> 'Shipping canceled') AS avg_scheduled_ship_days,
    AVG(actual_ship_days-scheduled_ship_days) FILTER (WHERE delivery_status <> 'Shipping canceled') AS avg_ship_variance
    FROM order_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_dates AS d
    ON o.ship_date_id = d.date_id
    WHERE d.year BETWEEN 2015 AND 2017
    GROUP BY d.year,d.quarter
    ORDER BY d.year,d.quarter
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT f.ship_mode, d.year,
    COUNT(order_id) AS total_noncanceled_orders,
    COUNT(order_id) FILTER (WHERE delivery_status = 'Late delivery') AS total_late_deliveries,
    COUNT(order_id) FILTER (WHERE delivery_status = 'Late delivery')/ COUNT(order_id)*100 AS late_delivery_rate,
    AVG(actual_ship_days) AS avg_actual_ship_days,
    AVG(scheduled_ship_days) AS avg_scheduled_ship_days,
    AVG(actual_ship_days-scheduled_ship_days) AS avg_ship_variance
    FROM order_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_dates AS d
    ON o.ship_date_id = d.date_id
    WHERE d.year BETWEEN 2015 AND 2017 AND f.delivery_status <> 'Shipping canceled'
    GROUP BY f.ship_mode,d.year
    ORDER BY f.ship_mode,d.year
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT order_status, delivery_status, COUNT(order_id) AS total_orders
    FROM order_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    GROUP BY order_status, delivery_status
    ORDER BY order_status,delivery_status
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(order_quantity) AS total_units_sold,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(net_sales)/COUNT(DISTINCT order_id) AS avg_order_value
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    WHERE f.delivery_status <> 'Shipping canceled' AND f.order_status IN ('COMPLETE','CLOSED')
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT d.year, SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(order_quantity) AS total_units_sold,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(net_sales)/COUNT(DISTINCT order_id) AS avg_order_value
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_dates AS d
    ON o.order_date_id = d.date_id
    WHERE f.delivery_status <> 'Shipping canceled' AND f.order_status IN ('COMPLETE','CLOSED') AND d.year BETWEEN 2015 AND 2017
    GROUP BY d.year
    ORDER BY d.year
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT d.year, d.quarter, SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(order_quantity) AS total_units_sold,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(net_sales)/COUNT(DISTINCT order_id) AS avg_order_value,
    SUM(order_quantity)/COUNT(DISTINCT order_id) AS avg_units_per_order,
    SUM(net_sales)/SUM(order_quantity) AS avg_sales_per_unit,
    SUM(profit)/SUM(order_quantity) AS avg_profit_per_unit
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_dates AS d
    ON o.order_date_id = d.date_id
    WHERE f.delivery_status <> 'Shipping canceled' AND f.order_status IN ('COMPLETE','CLOSED') AND d.year BETWEEN 2015 AND 2017
    GROUP BY d.year,d.quarter
    ORDER BY d.year,d.quarter
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT p.department_name,d.quarter, SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit,
    SUM(order_quantity) AS total_units_sold,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(net_sales)/SUM(order_quantity) AS avg_sales_per_unit,
    SUM(profit)/SUM(order_quantity) AS avg_profit_per_unit
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_dates AS d
    ON o.order_date_id = d.date_id
    INNER JOIN dim_product AS p
    ON o.product_id = p.product_id
    WHERE f.delivery_status <> 'Shipping canceled' AND f.order_status IN ('COMPLETE','CLOSED') AND d.year = 2017 AND d.quarter BETWEEN 3 AND 4
    GROUP BY p.department_name, d.quarter
    ORDER BY p.department_name, d.quarter
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT p.department_name, d.year, d.quarter, SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit,
    SUM(order_quantity) AS total_units_sold,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(net_sales)/SUM(order_quantity) AS avg_sales_per_unit,
    SUM(profit)/SUM(order_quantity) AS avg_profit_per_unit
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_dates AS d
    ON o.order_date_id = d.date_id
    INNER JOIN dim_product AS p
    ON o.product_id = p.product_id
    WHERE f.delivery_status <> 'Shipping canceled' AND f.order_status IN ('COMPLETE','CLOSED') AND d.year BETWEEN 2015 AND 2017
    AND p.department_name IN ('Book Shop','Discs Shop', 'Health and Beauty','Pet Shop', 'Technology')
    GROUP BY p.department_name, d.year, d.quarter
    ORDER BY p.department_name, d.year, d.quarter
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT p.department_name, d.year, d.quarter, SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit,
    SUM(order_quantity) AS total_units_sold,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(net_sales)/SUM(order_quantity) AS avg_sales_per_unit,
    SUM(profit)/SUM(order_quantity) AS avg_profit_per_unit
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_dates AS d
    ON o.order_date_id = d.date_id
    INNER JOIN dim_product AS p
    ON o.product_id = p.product_id
    WHERE d.year BETWEEN 2015 AND 2017
    AND p.department_name IN ('Book Shop','Discs Shop', 'Health and Beauty','Pet Shop', 'Technology')
    GROUP BY p.department_name, d.year, d.quarter
    ORDER BY p.department_name, d.year, d.quarter
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT p.department_name, p.product_name, p.product_price, d.quarter, 
    SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit,
    SUM(order_quantity) AS total_units_sold,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(net_sales)/SUM(order_quantity) AS avg_sales_per_unit,
    SUM(profit)/SUM(order_quantity) AS avg_profit_per_unit,
    SUM(discount)/SUM(gross_sales)*100 AS effective_discount_rate
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_dates AS d
    ON o.order_date_id = d.date_id
    INNER JOIN dim_product AS p
    ON o.product_id = p.product_id
    WHERE d.year = 2017 AND d.quarter IN (3,4)
    AND p.department_name IN ('Apparel')
    AND f.delivery_status <> 'Shipping canceled'
    AND f.order_status IN ('COMPLETE','CLOSED')
    GROUP BY p.department_name,p.product_name, p.product_price, d.quarter
    ORDER BY p.department_name, p.product_name, d.quarter
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT p.department_name, p.product_name, p.product_price, d.quarter, 
    SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit,
    SUM(order_quantity) AS total_units_sold,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(net_sales)/SUM(order_quantity) AS avg_sales_per_unit,
    SUM(profit)/SUM(order_quantity) AS avg_profit_per_unit,
    SUM(discount)/SUM(gross_sales)*100 AS effective_discount_rate
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_dates AS d
    ON o.order_date_id = d.date_id
    INNER JOIN dim_product AS p
    ON o.product_id = p.product_id
    WHERE d.year = 2017 AND d.quarter IN (3,4)
    AND p.department_name IN ('Fitness')
    AND f.delivery_status <> 'Shipping canceled'
    AND f.order_status IN ('COMPLETE','CLOSED')
    GROUP BY p.department_name,p.product_name, p.product_price, d.quarter
    ORDER BY p.department_name, p.product_name, d.quarter
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT p.department_name, p.product_name, p.product_price, d.quarter, 
    SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit,
    SUM(order_quantity) AS total_units_sold,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(net_sales)/SUM(order_quantity) AS avg_sales_per_unit,
    SUM(profit)/SUM(order_quantity) AS avg_profit_per_unit,
    SUM(discount)/SUM(gross_sales)*100 AS effective_discount_rate
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_dates AS d
    ON o.order_date_id = d.date_id
    INNER JOIN dim_product AS p
    ON o.product_id = p.product_id
    WHERE d.year = 2017 AND d.quarter IN (3,4)
    AND p.department_name IN ('Footwear')
    AND f.delivery_status <> 'Shipping canceled'
    AND f.order_status IN ('COMPLETE','CLOSED')
    GROUP BY p.department_name,p.product_name, p.product_price, d.quarter
    ORDER BY p.department_name, p.product_name, d.quarter
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT p.department_name, p.product_name, p.product_price, d.quarter, 
    SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit,
    SUM(order_quantity) AS total_units_sold,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(net_sales)/SUM(order_quantity) AS avg_sales_per_unit,
    SUM(profit)/SUM(order_quantity) AS avg_profit_per_unit,
    SUM(discount)/SUM(gross_sales)*100 AS effective_discount_rate
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_dates AS d
    ON o.order_date_id = d.date_id
    INNER JOIN dim_product AS p
    ON o.product_id = p.product_id
    WHERE d.year = 2017 AND d.quarter IN (3,4)
    AND p.department_name IN ('Outdoors')
    AND f.delivery_status <> 'Shipping canceled'
    AND f.order_status IN ('COMPLETE','CLOSED')
    GROUP BY p.department_name,p.product_name, p.product_price, d.quarter
    ORDER BY p.department_name, p.product_name, d.quarter
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT p.product_id, p.product_name, p.department_name,
    SUM(net_sales) AS total_net_sales,
    SUM(order_quantity) AS total_units_sold,
    SUM(profit) AS total_profit,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_product AS p
    ON o.product_id = p.product_id
    WHERE f.delivery_status <> 'Shipping canceled' AND f.order_status IN ('COMPLETE','CLOSED')
    GROUP BY p.product_id, p.department_name, p.product_name
    HAVING total_profit < 0
    ORDER BY total_profit ASC
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT COUNT(DISTINCT product_id) AS distinct_products
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    WHERE f.delivery_status <> 'Shipping canceled' AND f.order_status IN ('COMPLETE','CLOSED')
''').df())
# %%
print(con.execute('''
    SELECT f.ship_mode,
    SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit, 
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(net_sales)/COUNT(DISTINCT order_id) AS avg_order_value,
    COUNT(DISTINCT order_id) FILTER (WHERE delivery_status = 'Late delivery') AS total_late_deliveries,
    COUNT(DISTINCT order_id) FILTER (WHERE delivery_status = 'Late delivery')/COUNT(DISTINCT order_id)*100 AS late_delivery_rate,
    SUM(net_sales) FILTER (WHERE delivery_status = 'Late delivery') AS late_delivery_net_sales,
    SUM(profit) FILTER (WHERE delivery_status = 'Late delivery') AS late_delivery_profits,
    SUM(net_sales) FILTER (WHERE delivery_status = 'Late delivery')/ SUM(net_sales)*100 AS late_net_sales_percent
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    WHERE f.order_status IN ('COMPLETE','CLOSED') AND f.delivery_status <> 'Shipping canceled'
    GROUP BY ship_mode
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT f.ship_mode,
    CASE
        WHEN f.delivery_status IN ('Advance shipping','Shipping on time') THEN 'Non-Late'
        ELSE 'Late'
    END AS delivery_group,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit, 
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(net_sales)/COUNT(DISTINCT order_id) AS avg_order_value
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    WHERE f.order_status IN ('COMPLETE','CLOSED') AND f.delivery_status <> 'Shipping canceled'
    GROUP BY f.ship_mode, delivery_group
    ORDER BY f.ship_mode, delivery_group    
''').df().to_string(index=False))
# %%
print(con.execute('''
SELECT discount_rate, COUNT(*) AS total_order_items
FROM order_item_fact AS o
INNER JOIN dim_fulfilment AS f
ON o.fulfilment_id = f.fulfilment_id
WHERE f.order_status IN ('COMPLETE','CLOSED') AND f.delivery_status <> 'Shipping canceled'
GROUP BY discount_rate
ORDER BY discount_rate
''').df())
# %%
print(con.execute('''
    SELECT discount_rate, 
    COUNT(*) AS total_order_items,
    SUM(order_quantity) AS total_units_sold,
    SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(order_quantity)/COUNT(*) AS avg_units_per_order_item,
    SUM(profit)/SUM(order_quantity) AS avg_profit_per_unit,
    COUNT(*) FILTER (WHERE profit < 0)/ COUNT(*)*100 AS unprofitable_items_proportion
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment As f
    ON o.fulfilment_id = f.fulfilment_id
    WHERE delivery_status <> 'Shipping canceled' AND order_status IN ('COMPLETE','CLOSED')
    GROUP BY discount_rate
    ORDER BY discount_rate
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT p.product_id,p.product_name, p.product_price,
    COUNT(*) As total_order_items,
    COUNT(DISTINCT discount_rate) AS distinct_discount_rates
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment As f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_product AS p
    ON o.product_id = p.product_id
    WHERE delivery_status <> 'Shipping canceled' AND order_status IN ('COMPLETE','CLOSED')
    GROUP BY p.product_id, p.product_name, p.product_price
    ORDER BY total_order_items DESC
    LIMIT 5
''').df().to_string(index=False))
#%%
print(con.execute('''
    SELECT p.product_id, p.product_name, discount_rate, 
    COUNT(*) AS total_order_items,
    SUM(order_quantity) AS total_units_sold,
    SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(order_quantity)/COUNT(*) AS avg_units_per_order_item,
    SUM(profit)/SUM(order_quantity) AS avg_profit_per_unit,
    COUNT(*) FILTER (WHERE profit < 0)/ COUNT(*)*100 AS unprofitable_items_proportion
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment As f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_product AS p
    ON o.product_id = p.product_id
    WHERE p.product_id = 365 AND delivery_status <> 'Shipping canceled' AND order_status IN ('COMPLETE','CLOSED')
    GROUP BY p.product_id, product_name, discount_rate
    ORDER BY discount_rate
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT p.product_id, p.product_name, discount_rate, 
    COUNT(*) AS total_order_items,
    SUM(order_quantity) AS total_units_sold,
    SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(order_quantity)/COUNT(*) AS avg_units_per_order_item,
    SUM(profit)/SUM(order_quantity) AS avg_profit_per_unit,
    COUNT(*) FILTER (WHERE profit < 0)/ COUNT(*)*100 AS unprofitable_items_proportion,
    SUM(net_sales)/SUM(order_quantity) AS avg_net_sales_per_unit,
    (SUM(net_sales)-SUM(profit))/SUM(order_quantity) AS implied_cost_per_unit
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment As f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_product AS p
    ON o.product_id = p.product_id
    WHERE p.product_id = 365 AND delivery_status <> 'Shipping canceled' AND order_status IN ('COMPLETE','CLOSED')
    GROUP BY p.product_id, product_name, discount_rate
    ORDER BY discount_rate
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT p.product_id, p.product_name, discount_rate, 
    COUNT(*) AS total_order_items,
    SUM(order_quantity) AS total_units_sold,
    SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(order_quantity)/COUNT(*) AS avg_units_per_order_item,
    SUM(profit)/SUM(order_quantity) AS avg_profit_per_unit,
    COUNT(*) FILTER (WHERE profit < 0)/ COUNT(*)*100 AS unprofitable_items_proportion,
    SUM(net_sales)/SUM(order_quantity) AS avg_net_sales_per_unit,
    (SUM(net_sales)-SUM(profit))/SUM(order_quantity) AS implied_cost_per_unit
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment As f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_product AS p
    ON o.product_id = p.product_id
    WHERE p.product_id = 403 AND delivery_status <> 'Shipping canceled' AND order_status IN ('COMPLETE','CLOSED')
    GROUP BY p.product_id, product_name, discount_rate
    ORDER BY discount_rate
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT p.product_id, p.product_name, discount_rate, 
    COUNT(*) AS total_order_items,
    SUM(order_quantity) AS total_units_sold,
    SUM(net_sales) AS total_net_sales,
    SUM(profit) AS total_profit,
    SUM(profit)/SUM(net_sales)*100 AS profit_margin,
    SUM(order_quantity)/COUNT(*) AS avg_units_per_order_item,
    SUM(profit)/SUM(order_quantity) AS avg_profit_per_unit,
    COUNT(*) FILTER (WHERE profit < 0)/ COUNT(*)*100 AS unprofitable_items_proportion,
    SUM(net_sales)/SUM(order_quantity) AS avg_net_sales_per_unit,
    (SUM(net_sales)-SUM(profit))/SUM(order_quantity) AS implied_cost_per_unit
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment As f
    ON o.fulfilment_id = f.fulfilment_id
    INNER JOIN dim_product AS p
    ON o.product_id = p.product_id
    WHERE p.product_id = 1004 AND delivery_status <> 'Shipping canceled' AND order_status IN ('COMPLETE','CLOSED')
    GROUP BY p.product_id, product_name, discount_rate
    ORDER BY discount_rate
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT f.order_status,COUNT(DISTINCT order_id) AS distinct_order_count, SUM(net_sales) AS total_net_sales, SUM(profit) AS total_profit
    FROM order_item_fact AS o
    INNER JOIN dim_fulfilment AS f
    ON o.fulfilment_id = f.fulfilment_id
    WHERE f.delivery_status = 'Shipping canceled'
    GROUP BY f.order_status 
''').df().to_string(index=False))
# %%
print(con.execute('''
    SELECT COUNT(*) AS total_financial_orders,
        COUNT(*) FILTER (WHERE order_profit < 0) AS unprofitable_orders,
        COUNT(*) FILTER (WHERE order_profit < 0) * 100.0 
            / COUNT(*) AS unprofitable_order_rate
    FROM (
        SELECT o.order_id, SUM(o.profit) AS order_profit
        FROM order_item_fact AS o
        INNER JOIN dim_fulfilment AS f
        ON o.fulfilment_id = f.fulfilment_id
        WHERE f.delivery_status <> 'Shipping canceled'
        AND f.order_status IN ('COMPLETE', 'CLOSED')
        GROUP BY o.order_id
    ) AS order_profitability
''').df().to_string(index=False))
# %%
