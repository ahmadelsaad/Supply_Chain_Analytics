# Data Documentation

## 1. Initial Data Exploration

- Total records: 180,519
- Total columns: 53
- Distinct order-country values: 164
- File encoding used: Latin-1
- Default UTF-8 encoding resulted in a UnicodeDecodeError.

## 2. Missing Value Assessment

| Column | Missing Records | Proposed Action |
|---|---:|---|
| Customer Lname | 8 | Remove for privacy and analytical relevance |
| Customer Zipcode | 3 | Retain pending relevance assessment |
| Order Zipcode | 155,679 | Retain for potential US-specific analysis |
| Product Description | 180,519 | Remove entirely |

### ZIP Code Investigation

All 24,840 US order-item records contain ZIP codes, while all 155,679 non-US records lack ZIP codes.

The missing values follow a geographic pattern. Order ZIP codes will not be imputed and will be excluded from global predictive modeling.

## 3. Additional Data Quality Findings

- Order and shipping dates are stored as strings.
- ZIP codes are stored as floating-point numbers.
- Some geographic names are stored in Spanish and require standardization.

Date columns were converted to datetime in memory for exploration. The original CSV remains unchanged; no permanent cleaning has been performed.

## 4. Data Granularity
- Each row represents an individual order item.
- Total records: 180,519
- Unique orders: 65,752
- Primary key: Order Item Id
- Duplicate rows: 0
- Relationship: One order to many order items.

## 5. Historical Coverage and Order Size Distribution

- Order dates: January 1, 2015 through January 31, 2018.
- Shipping dates: January 3, 2015 through February 6, 2018.

| Year | Order-item records |
|---|---:|
| 2015 | 62,650 |
| 2016 | 62,550 |
| 2017 | 53,196 |
| 2018 (January only) | 2,123 |

Monthly line-item counts declined in late 2017 while monthly unique order counts increased. Average recorded line items per order fell from approximately three in May–September 2017 to 1.073 in October and 1.0 in November–January. The partial 2018 period should not be compared directly with full years.

### Order Size Distribution Anomaly

A significant change in the number of recorded line
items per order was identified in October 2017.

- Before October 2017, approximately 20.07% of orders
  contained a single line item.
- From October 2017 onward, 99.25% of orders contained
  a single line item.
- From November 2017 through January 2018, every
  recorded order contained exactly one line item.

This inconsistency may affect sales trends, average
order value, and other order-level performance metrics.

Before October 2017, 11,510 of 57,349 orders contained one line item. From October 2017 onward, 8,340 of 8,403 orders contained one line item.

The cause remains unverified. All records will be
retained until an appropriate treatment is determined.

## 6. Shipping Duration Validation

The actual shipping duration was examined using the upper interquartile range (IQR) rule and the minimum recorded value.

| Statistic | Value |
|---|---:|
| First quartile | 2 days |
| Third quartile | 5 days |
| IQR | 3 days |
| Upper bound (Q3 + 1.5 × IQR) | 9.5 days |
| Records above upper bound | 0 |
| Minimum duration | 0 days |

No upper statistical outliers or negative shipping durations were identified. Zero-day shipping was considered plausible. No cleaning is proposed based on these checks. The absence of upper outliers does not establish that all shipments were on time.

## 7. Numerical Validity Assessment

Descriptive statistics were reviewed for selected financial and operational columns using `describe().T`. All six columns contained 180,519 non-null values. Monetary values below are rounded to two decimal places.

| Column | Minimum | Maximum |
|---|---:|---:|
| Days for shipment (scheduled) | 0 | 4 |
| Sales per customer | 7.49 | 1,939.99 |
| Order Item Discount Rate | 0% | 25% |
| Order Item Product Price | 9.99 | 1,999.99 |
| Order Item Quantity | 1 | 5 |
| Order Item Total | 7.49 | 1,939.99 |

No negative sales totals, negative prices, nonpositive quantities, negative scheduled shipping durations, or discount rates outside the expected 0–100% range were identified in the selected columns. No records require removal based on these checks.

Order Item Total was prioritized over Sales because the analysis is concerned with the final sales amount after discounts. Sales was not separately validated in this check. Negative profit values were not treated as inherently invalid because transactions can generate losses.

## 8. Redundant Column Assessment

Sales per customer and Order Item Total displayed identical descriptive statistics. A row-level comparison using `Series.equals()` returned `True`, confirming identical values across all 180,519 records.

Proposed action: remove Sales per customer and retain Order Item Total. The former has an ambiguous definition, while the latter more clearly describes the final amount at the order-item level. Removing the redundant column will not lose information represented by these values.

## 9. Date Consistency Assessment

The order and shipping date columns were converted to datetime in memory and compared row by row using Boolean filtering. No records had a shipping date earlier than the corresponding order date.

No date records require removal based on this check.

## 10. Exploration Conclusion and Proposed Cleaning Actions

| Field or issue | Proposed action |
|---|---|
| Customer Lname | Remove for privacy and analytical relevance |
| Product Description | Remove entirely; all values missing |
| Sales per customer | Remove; redundant with Order Item Total |
| Customer Zipcode | Retain pending relevance assessment |
| Order Zipcode | Retain for potential US-specific analysis; do not impute; exclude from global predictive modeling |
| Date columns | Convert to datetime in the cleaning process |
| ZIP code data types | Review representation to preserve postal-code formatting |
| Geographic names | Standardize inconsistent language representations |
| October 2017 order-size anomaly | Retain records; document limitation and assess impact on relevant metrics |

Exploration is complete for the planned checks. These checks establish selected aspects of internal validity, completeness, uniqueness and consistency, but cannot independently establish the accuracy of the source transactions. The cause of the order-size anomaly remains unknown. No permanent transformations or record removals have been applied to the raw dataset.

### Method References

- [Pandas descriptive statistics](https://pandas.pydata.org/docs/reference/api/pandas.Series.describe.html)
- [Pandas quantiles](https://pandas.pydata.org/docs/reference/api/pandas.Series.quantile.html)
- [Pandas Series equality](https://pandas.pydata.org/docs/reference/api/pandas.Series.equals.html)

## 11. Data Cleaning and Standardization

Cleaning was implemented in `python/clean_data.py` using Pandas. The raw CSV was preserved. The final decisions below supersede the proposed actions in Sections 2 and 10.

### 11.1 Column Removal

| Removed column | Reason |
|---|---|
| Sales per customer | Identical to Order Item Total |
| Late_delivery_risk | Identical to the binary indicator derived from Delivery Status |
| Customer City | Outside the selected analytical scope |
| Customer Country | Outside the selected analytical scope |
| Customer Email | Unnecessary personal information |
| Customer Fname | Unnecessary personal information |
| Customer Lname | Unnecessary personal information |
| Customer Password | Unnecessary sensitive field |
| Customer State | Outside the selected analytical scope |
| Customer Street | Unnecessary personal information |
| Customer Zipcode | Outside the selected analytical scope |
| Latitude | Not required for planned analysis |
| Longitude | Not required for planned analysis |
| Order Zipcode | Missing for all non-US records; not required for planned analysis |
| Product Description | Entirely missing |
| Product Image | Not required for planned analysis |
| Product Status | Constant value |
| Order Customer Id | Identical to Customer Id |
| Product Category Id | Identical to Category Id |
| Order Item Cardprod Id | Identical to Product Card Id |
| Order Item Product Price | Identical to Product Price |
| Benefit per order | Identical to Order Profit Per Order |

Redundant fields were verified using `Series.equals()` across all records. For Late_delivery_risk, the condition `Delivery Status == "Late delivery"` was converted to integers before comparison. All redundancy comparisons returned `True`.

A total of 22 columns were removed using `DataFrame.drop()`, reducing the column count from 53 to 31 (41.51%). No rows were removed. Customer Id and Customer Segment were retained, along with order destination geography, gross sales and net sales.

### 11.2 Missing Values

All four columns originally containing null values were removed during column selection. A subsequent `isna().sum()` check confirmed that no null values remained. No imputation or row deletion was required. This check does not independently detect whitespace-only strings.

### 11.3 Date Conversion

The order and shipping date columns were converted from strings to datetime using `pd.to_datetime()`. Both were verified as `datetime64[us]` in the working DataFrame. The original timestamps were retained.

### 11.4 Country Standardization

The 164 distinct values in Order Country were reviewed. A translation dictionary and `Series.replace()` were used to standardize Spanish names to recognizable English reporting names. Examples include Estados Unidos to United States, Alemania to Germany, and Sierra Leona to Sierra Leone. Modern names such as North Macedonia and Eswatini were selected for reporting consistency. Territories were retained as separate geographic locations.

Post-transformation checks confirmed 164 distinct geographic values, zero null country values, and 180,519 records.

### 11.5 Column Naming Convention

All retained columns were renamed using a dictionary and `DataFrame.rename()` to establish concise, SQL-friendly snake_case names. The resulting column list was checked against the intended names.

| Original column | Cleaned column |
|---|---|
| Type | payment_type |
| Days for shipping (real) | actual_ship_days |
| Days for shipment (scheduled) | scheduled_ship_days |
| Delivery Status | delivery_status |
| Category Id | category_id |
| Category Name | category_name |
| Customer Id | customer_id |
| Customer Segment | customer_segment |
| Department Id | department_id |
| Department Name | department_name |
| Market | market |
| Order City | order_city |
| Order Country | order_country |
| order date (DateOrders) | order_date |
| Order Id | order_id |
| Order Item Discount | discount |
| Order Item Discount Rate | discount_rate |
| Order Item Id | order_item_id |
| Order Item Profit Ratio | profit_ratio |
| Order Item Quantity | order_quantity |
| Sales | gross_sales |
| Order Item Total | net_sales |
| Order Profit Per Order | profit |
| Order Region | order_region |
| Order State | order_state |
| Order Status | order_status |
| Product Card Id | product_id |
| Product Name | product_name |
| Product Price | product_price |
| shipping date (DateOrders) | ship_date |
| Shipping Mode | ship_mode |

## 12. Final Data Validation

| Metric | Original | Cleaned |
|---|---:|---:|
| Records | 180,519 | 180,519 |
| Columns | 53 | 31 |
| Columns containing null values | 4 | 0 |
| Duplicate rows | 0 | 0 |
| Unique order IDs | 65,752 | 65,752 |
| Unique order item IDs | 180,519 | 180,519 |
| Distinct order-country values | 164 | 164 |

All planned final checks passed in the working DataFrame. The row granularity remains one order line item, and `order_item_id` remains the candidate primary key. The October 2017 order-size anomaly remains documented; no records were excluded or adjusted to address it.

## 13. Cleaned Dataset Export

- Source: `data/raw/DataCoSupplyChainDataset.csv`
- Cleaning script: `python/clean_data.py`
- Output: `data/processed/cleaned_supply_chain.csv`

The cleaned dataset was exported using:

```python
df.to_csv("data/processed/cleaned_supply_chain.csv", index=False)
```

The export excludes the Pandas row index and preserves the raw source file. CSV does not store native datetime data types; the date columns should be assigned appropriate types when imported into SQL. Export completion was confirmed by the project author; validation counts above refer to the in-memory DataFrame before export.

Data cleaning is complete for the planned scope. The processed dataset is ready for the next phase of database development, subject to normal import validation.

### Cleaning Method References

- [Pandas column removal](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop.html)
- [Pandas datetime conversion](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html)
- [Pandas value replacement](https://pandas.pydata.org/docs/reference/api/pandas.Series.replace.html)
- [Pandas column renaming](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.rename.html)
- [Pandas CSV export](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_csv.html)


## 14. Database Setup

DuckDB was selected for database development because it integrates with Python and is designed for analytical workloads.

The cleaned CSV was imported into a staging table called `staging_supply_chain` using `read_csv_auto()`. Database development was completed in `python/setup_database.py`, with the database stored in `database/supply_chain.duckdb`.

After importing the data, the record count, column count, data types, missing values, and duplicates were checked again to ensure the data was imported correctly.

The staging table contained 180,519 records and 31 columns, with no missing values or duplicate rows.

## 15. Database Design

A galaxy schema was selected because the dataset contains information at two different levels of granularity. Shipping information applies to an entire order, while sales, profit, discounts, and quantities apply to individual order items.

To avoid double counting order-level information, the data was separated into two fact tables:

- `order_fact` — one record per order, primarily used for operational and shipping analysis.
- `order_item_fact` — one record per order item, primarily used for sales and profitability analysis.

Six dimension tables were created to support the planned analysis:

- `dim_customer`
- `dim_product`
- `dim_payment`
- `dim_fulfilment`
- `dim_order_location`
- `dim_dates`

The customer, fulfilment, and date dimensions are shared between both fact tables.

The two fact tables were not directly connected through a foreign key relationship because of their different levels of granularity. However, `order_id` was retained in `order_item_fact` to support calculations such as average order value and distinct order counts.

## 16. Pre-Implementation Validation

Before creating the tables, several checks were performed to ensure the proposed database structure was appropriate for the dataset.

Order-level attributes were checked to confirm that they remained consistent across all items belonging to the same order. Similar checks were performed on product attributes and customer segments using their respective identifiers.

Product prices were also confirmed to be consistent for each product, allowing them to be stored in the product dimension.

All consistency checks passed, and `order_item_id` was confirmed to be unique across all 180,519 records.

## 17. Database Implementation

The dimension tables were created and populated before the fact tables. Primary keys, foreign keys, NOT NULL constraints, and uniqueness constraints were implemented where appropriate.

Existing customer and product identifiers were retained, while new identifiers were generated for the payment, fulfilment, and location dimensions using `ROW_NUMBER()`.

The date dimension was created separately using `GENERATE_SERIES()` to generate a continuous calendar from January 1, 2015 through February 6, 2018. Additional columns were created to support weekly, monthly, quarterly, and yearly analysis.

The date dimension is referenced twice in `order_fact` to allow analysis based on both order dates and shipping dates.

Once the dimensions were populated, joins were used to retrieve the appropriate dimension identifiers from staging and populate the fact tables. Duplicate order-level records were removed using `DISTINCT` when populating `order_fact`.

### Final Record Counts

- `dim_customer`: 20,652
- `dim_product`: 118
- `dim_payment`: 4
- `dim_fulfilment`: 64
- `dim_order_location`: 3,772
- `dim_dates`: 1,133
- `order_fact`: 65,752
- `order_item_fact`: 180,519

All record counts matched their expected values.

## 18. Database Validation

After populating the database, additional validation was performed to ensure no records or aggregate measures were lost during the transformation.

### Record Validation

The total and distinct identifier counts were compared for both fact tables. LEFT JOIN anti-joins were also used to identify any staging records that were missing from either fact table.

No missing or duplicate order or order-item identifiers were identified. Both fact tables were populated without constraint violations.

### Financial and Quantity Reconciliation

The following totals were calculated from both the staging table and `order_item_fact`:

- Gross sales
- Net sales
- Profit
- Discount
- Order quantity

The difference between the staging and fact table totals was calculated for each measure. All five differences returned zero.

Discount rates and profit ratios were excluded because summing percentages and ratios does not produce meaningful results.

### Shipping Reconciliation

Shipping durations were compared between staging and `order_fact`. Since staging contains multiple records per order, distinct order records were selected before calculating the totals.

Both tables returned a total of 230,191 actual shipping days and 192,931 scheduled shipping days, resulting in zero differences.

## 19. Database Implementation Conclusion

All eight tables were successfully created, populated, and validated. No order or order-item identifiers were lost, and all examined financial, quantity, and shipping totals were preserved.

The staging table was retained for future validation and reference.

The October 2017 order-size anomaly remains unresolved and will need to be considered when analyzing historical performance.

Database implementation is complete, and the data is ready for exploratory data analysis.

## 20. Exploratory Data Analysis

Following the implementation and validation of the database, exploratory data analysis was conducted to evaluate the company's financial and operational performance.

The analysis began by establishing overall performance metrics before investigating specific areas of concern.

## 21. Baseline Performance Metrics

Financial and purchasing metrics:

- Total net sales: $33.05 million
- Total profit: $3.97 million
- Profit margin: 12.00%
- Total orders: 65,752
- Total units sold: 384,079
- Average order value: $502.71

Shipping performance metrics:

- Total late deliveries: 36,048
- Late delivery rate: 57.31%
- Total cancelled shipments: 2,855
- Shipping cancellation rate: 4.34%
- Average actual shipping duration: 3.50 days
- Average scheduled shipping duration: 2.94 days
- Average shipping variance: +0.57 days

Cancelled shipments were excluded from the late delivery rate and shipping duration calculations because they did not represent completed shipping activity.

Although the company generated an overall profit, the aggregated financial metrics were not sufficient to determine whether financial performance was improving or declining.

The late delivery rate was identified as a major operational concern, with more than half of non-cancelled shipments failing to meet their scheduled shipping commitments.

## 22. Shipping Mode Performance Analysis

The initial investigation focused on determining whether the high late delivery rate was associated with the company's scheduled shipping commitments across different shipping modes.

Each shipping mode was evaluated using shipment volume, late deliveries, late delivery rate, average scheduled shipping duration, average actual shipping duration, and average shipping variance.

### Key Findings

**First Class**

- Recorded a 100% late delivery rate across 9,602 non-cancelled shipments.
- Every shipment took two days despite a scheduled duration of one day.
- The consistent delay indicates a systematic mismatch between scheduled and actual shipping performance.

**Second Class**

- Recorded a late delivery rate of approximately 80%.
- Shipments took an average of four days despite a scheduled duration of two days.
- Approximately 60% of shipments took at least twice their scheduled shipping duration.
- Actual shipping durations were comparable to Standard Class, despite the shorter scheduled commitment.

**Standard Class**

- Recorded the lowest late delivery rate at approximately 40%.
- Accounted for 14,995 late deliveries, representing approximately 41.6% of all late deliveries.
- Average actual shipping duration was approximately equal to the scheduled duration.

Further investigation revealed that early shipments offset late shipments when calculating average shipping variance. This demonstrated that average variance alone was not sufficient to evaluate shipping reliability.

**Same Day**

- Recorded a late delivery rate of approximately 48%.
- All late shipments took one day instead of the scheduled zero days.
- The average shipping variance was caused by a substantial number of missed same-day commitments rather than a small number of extreme delays.

## 23. Shipping Mode Recommendations

Based on the findings, the following recommendations were developed:

- Evaluate restricting Same Day shipping to customers within a reasonable distance of a shipping facility to improve the likelihood of meeting same-day commitments.
- Prioritize an investigation into First Class shipping operations to determine why every non-cancelled shipment exceeded its scheduled duration.
- Investigate Second Class shipping operations to determine why shipments experience significant delays and take approximately as long as Standard Class shipments.
- Consider both late delivery rates and the total number of affected shipments when prioritizing operational improvements.
- Evaluate whether existing shipping commitments can realistically be achieved with current operational resources. If operational improvements cannot resolve the delays, adjust scheduled shipping durations to reflect achievable service levels.

## 24. Shipping Mode Analysis Limitations

The available data allowed for the identification and measurement of shipping performance issues but did not provide sufficient information to determine their underlying causes.

Information regarding shipping facility locations, transportation distances, warehouse processing times, carrier performance, staffing, and operational resources was unavailable.

Additionally, the perfectly consistent First Class shipping pattern warrants further verification of how shipping information was recorded.

The findings suggest a potential misalignment between shipping commitments and operational capabilities. However, additional operational data would be required to determine whether the delays result from unrealistic commitments, operational inefficiencies, or other factors.

## 25. Annual Shipping Performance

Historical shipping performance was analyzed using shipping dates rather than order dates to evaluate when shipping activity occurred. The analysis was limited to 2015–2017 because 2018 contained only partial-year data.

Key findings:

- Recorded order volume increased from 20,691 in 2015 to 21,815 in 2017, an increase of approximately 5.43%.
- The late delivery rate increased from 57.04% in 2015 to 57.66% in 2016 before returning to approximately 57.04% in 2017.
- Shipping cancellation rates remained relatively stable at approximately 4.3%.
- Average actual shipping duration remained approximately 3.5 days throughout the three years.
- Average shipping variance remained between 0.55 and 0.58 days.

Although shipping performance improved slightly between 2016 and 2017, there was no meaningful improvement across the entire three-year period.

The increase in recorded order volume should also be interpreted cautiously due to the change in order composition identified in late 2017.

## 26. Quarterly Shipping Performance

Shipping performance was further examined quarterly to determine whether annual results concealed significant fluctuations or seasonal patterns.

Key findings:

- The highest quarterly late delivery rate was 58.27% in Q2 2016.
- The lowest quarterly late delivery rate was 56.23% in Q2 2017.
- Cancellation rates remained between approximately 4.05% and 4.60%.
- No clear recurring seasonal pattern was identified in shipping performance.
- Recorded order volume increased by approximately 18.65% between Q3 and Q4 2017, while the late delivery rate decreased slightly.

The quarterly results reinforced the annual findings. Despite minor fluctuations, shipping performance remained consistently poor throughout the three-year period.

## 27. Historical Performance by Shipping Mode

The final shipping investigation examined each shipping mode annually to determine whether stable overall performance concealed improvements or deterioration within individual shipping services.

**First Class**

- Maintained a 100% late delivery rate throughout all three years.
- Average actual shipping duration remained two days against a scheduled duration of one day.

**Second Class**

- Maintained a late delivery rate between approximately 79.59% and 80.19%.
- Average actual shipping duration remained approximately four days against a scheduled duration of two days.

**Standard Class**

- Maintained a late delivery rate between approximately 39.35% and 40.39%.
- No meaningful sustained improvement was identified.

**Same Day**

- The late delivery rate decreased from 47.00% in 2015 to 45.21% in 2016.
- Performance deteriorated in 2017, with the late delivery rate increasing to 52.98%.
- Late shipments increased from 491 in 2016 to 605 in 2017, an increase of approximately 23.22%.

Same Day experienced the most notable change in performance, with its late delivery rate increasing by 7.77 percentage points between 2016 and 2017.

Scheduled shipping durations remained unchanged across all four shipping modes throughout the three years.

## 28. Shipping and Operational Analysis Conclusion

The shipping analysis identified persistent operational performance issues rather than isolated periods of poor performance.

First Class and Second Class consistently failed to meet their scheduled shipping commitments, while Standard Class accounted for the largest number of late shipments. Same Day also experienced a notable deterioration in 2017.

The historical findings further support the recommendations outlined in Section 23, particularly the need to investigate underperforming shipping services and evaluate whether existing shipping commitments are achievable with current operational resources.

Management should also prioritize investigating the deterioration in Same Day performance between 2016 and 2017.

Although the analysis successfully identified and quantified these performance issues, the available data does not provide sufficient information to establish their underlying causes or determine whether corrective actions were attempted during the analyzed period.

Shipping and operational analysis is complete for the planned scope. The next stage of analysis will focus on sales, profitability, and financial performance.

## 29. Financial Analysis Business Rules

Before beginning the financial analysis, order statuses and delivery statuses were examined to determine which transactions should be included in financial performance calculations.

The initial financial metrics in Section 21 included all recorded transactions, regardless of their status.

For the remaining financial analysis, the following business rules were established:

- Exclude orders with a delivery status of Shipping canceled.
- Include only orders with an order status of COMPLETE or CLOSED.
- Exclude pending, processing, on-hold, suspected fraud, and payment review orders.

These rules were established to focus the financial analysis on orders considered finalized. However, the available data does not independently confirm that payment was received or revenue was recognized for every included order.

These restrictions apply only to financial analysis. The underlying database and previously established shipping analysis remain unchanged.

## 30. Revised Financial Baseline Metrics

The financial baseline metrics were recalculated using the established filtering rules.

- Total net sales: $14.48 million
- Total profit: $1.78 million
- Total orders: 28,965
- Total units sold: 168,082
- Profit margin: 12.29%
- Average order value: $499.80

Approximately 44.05% of all recorded orders met the financial inclusion criteria.

Although total net sales decreased substantially compared to the original baseline, profit margin and average order value remained relatively consistent.

The excluded sales should not be interpreted as lost revenue because some excluded orders may have been finalized at a later date.

## 31. Annual Financial Performance

Historical financial performance was examined using order dates to evaluate purchasing activity. The analysis was limited to 2015–2017 because 2018 contained only partial-year data.

Key findings:

- Net sales increased slightly from $4.86 million in 2015 to $4.87 million in 2016 before declining to $4.61 million in 2017.
- Recorded order volume increased from 9,214 in 2015 to 9,568 in 2017, an increase of approximately 3.84%.
- Total units sold decreased by approximately 24.35% between 201

## 43. Power BI Data Preparation and Modeling

A Python script, `python/export_power_bi.py`, was created to automate the export of all eight dimensional database tables from DuckDB into individual CSV files. The exported record counts were validated before importing the files into Power BI.

The existing galaxy schema was recreated in Power BI using ten one-to-many relationships, consisting of nine active relationships and one inactive relationship.

The inactive shipping date relationship was utilized through the DAX USERELATIONSHIP function, allowing financial performance to be analyzed by order date and operational performance by shipping date.

## 44. DAX Measures and Calculations

A dedicated measures table was created to organize the financial and operational calculations. Existing business rules established during exploratory analysis were incorporated into the measures to maintain consistency.

Several additional calculations were developed to support interactive reporting:

- **Year-over-year performance:** Percentage changes for financial amounts and order volumes, and percentage-point differences for rate-based metrics. Comparisons were restricted to complete years with available prior-year data.
- **Product revenue concentration:** A disconnected calculated table and DAX ranking logic were implemented to dynamically display the five highest-revenue products alongside the remaining product portfolio.
- **Unprofitable order rate:** Calculated by evaluating total profit at the individual order level. Approximately 20.78% of qualifying orders generated negative profit.
- **Net product losses:** Calculated by aggregating the negative cumulative profit of unprofitable products within the selected reporting period.
- **Potential profit loss from cancellations:** Approximately $75,350 in potential profit was associated with cancelled orders. This amount does not represent a confirmed financial loss.

## 45. Dashboard Development

A four-page interactive Power BI dashboard was developed to communicate the findings from the exploratory analysis:

- **Executive Overview:** High-level financial and operational performance monitoring.
- **Fulfilment Performance:** Shipping reliability, service commitments, and historical shipping performance.
- **Sales Performance:** Purchasing activity, departmental sales, and product revenue concentration.
- **Profitability & Loss Analysis:** Historical profitability, financial exceptions, and loss-making products.

Synchronized year, quarter, and month filters were implemented across all four pages. Field parameters were used to allow users to dynamically change historical visualizations between yearly, quarterly, monthly, and daily views.

Additional functionality included department-to-product drill-down, conditional formatting, dynamic product rankings, and interactive tooltips.

A consistent visual theme and navigation sidebar were maintained throughout the dashboard.

## 46. Dashboard Validation

Selected Power BI measures were compared against SQL results throughout development to verify calculation accuracy and consistency.

Validation included overall performance metrics, annual and quarterly results, departmental sales, product revenue concentration, and financial exception calculations.

Reporting filters, drill-down functionality, dynamic rankings, year-over-year comparisons, and page navigation were also tested.

The examined results matched the corresponding SQL calculations. These checks were limited to selected reporting periods and filter combinations.

## 47. Project Conclusion

The project successfully transformed 180,519 raw order-item records into a structured dimensional database and an interactive four-page Power BI dashboard.

The completed solution supports financial and operational performance monitoring, historical comparisons, product-level investigations, and the identification of business performance issues.

The dashboard incorporates the findings, business rules, and limitations established throughout the exploratory analysis. 
