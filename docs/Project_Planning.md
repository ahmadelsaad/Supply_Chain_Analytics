# Supply Chain Performance & Predictive Analytics

**Author:** Ahmad Elsaad  
**Start Date:** December 18, 2026

## 1. Business Problem

A global retail company wants to better understand its financial and operational performance, identify factors associated with underperformance, and proactively identify orders at risk of late shipment.

This project aims to transform historical supply chain data into actionable business insights through performance reporting, statistical analysis, and predictive modeling.

## 2. Project Objectives

- Evaluate financial and operational performance.
- Measure historical growth and performance trends.
- Compare performance across markets, regions, products, and shipping methods.
- Investigate factors associated with shipping delays and low profitability.
- Develop a predictive model to identify orders at risk of late shipment.
- Explain model predictions and provide data-driven business recommendations.

## 3. Project Scope

The project will analyze 180,519 order-item records across 53 variables from the DataCo Supply Chain dataset, covering 2015–2018.

The analysis will include sales, profitability, order volume, shipping performance, geographic markets, and product performance.

Inventory management, supplier performance, and transportation distance are excluded due to insufficient data.

## 4. Key Performance Indicators

### Financial Performance
- Gross sales
- Net sales
- Total reported profit
- Profit margin
- Average order value

### Business Volume and Growth
- Total orders
- Total units sold
- Total non-canceled shipments
- Year-over-year revenue growth
- Year-over-year order growth
- Year-over-year profit growth

### Operational Performance
- Late-shipment rate
- On-time or early shipment rate
- Average shipping delay
- Cancellation rate

KPI formulas and aggregation rules will be finalized during data exploration.

## 5. Analytical Questions

- How has financial and operational performance changed over time?
- Which markets and product categories generate the most sales and profit?
- Which markets generate high sales but low profit margins?
- Which shipping methods have the highest late-shipment rates?
- Is higher order volume associated with increased shipping delays?
- Are order quantity, product category, geographic region, and shipping commitments associated with shipping performance?
- Can late-shipment risk be predicted when an order is placed?
- Which variables contribute most to predicted shipping risk?

## 6. Analytical Approach

| Analytics Type | Purpose |
|---|---|
| Descriptive | Measure historical business performance. |
| Diagnostic | Investigate factors associated with performance differences. |
| Predictive | Estimate the probability of late shipment. |
| Explainable | Interpret the factors influencing model predictions. |
| Prescriptive | Recommend potential business improvements. |

## 7. Technical Requirements

- Clean and validate data using Python and Pandas.
- Store structured data in DuckDB and perform analytical queries using SQL.
- Prevent duplicate order counting and predictive data leakage.
- Apply statistical analysis to evaluate relationships.
- Train and evaluate predictive models against a baseline using unseen orders.
- Automate data processing and analytical workflows using Python.
- Develop interactive Power BI dashboards.
- Document analytical methods, findings, and limitations.
- Protect customer information and preserve the original dataset.

## 8. Expected Deliverables

- Cleaned and validated dataset.
- SQL database and analytical queries.
- Statistical and exploratory analysis.
- Validated predictive model.
- Interactive Power BI dashboards.
- Quantifiable findings and business recommendations.
- Reproducible project documentation.

## 9. Success Criteria

The project will be considered successful when it accurately measures business performance, identifies meaningful performance relationships, evaluates predictive capabilities on unseen data, and communicates actionable findings supported by evidence.

## 10. Data Source

DataCo SMART Supply Chain for Big Data Analysis.

Constante, Fabian; Silva, Fernando; Pereira, António (2019). Mendeley Data, Version 5.

Source: https://doi.org/10.17632/8gx2fvg2k6.5

License: Creative Commons Attribution 4.0 International (CC BY 4.0).

Raw datasets and customer information will not be publicly redistributed.
