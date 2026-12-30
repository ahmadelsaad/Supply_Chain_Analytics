# Supply Chain Analytics

## Project Overview

An end-to-end data analytics project focused on evaluating supply chain operations, fulfilment efficiency, sales performance, and profitability.

The project transforms 180,519 order-item records representing 65,752 orders into a structured analytical database and an interactive Power BI dashboard designed to support business decision-making.

## Technologies Used

- Python (Pandas, NumPy)
- SQL
- DuckDB
- Power BI
- DAX
- Git and GitHub

## Project Scope

- Cleaned and transformed 180,519 records, reducing the dataset from 53 to 31 relevant columns.
- Designed and implemented an eight-table galaxy schema consisting of two fact tables and six dimension tables.
- Validated data integrity, table relationships, and financial and operational calculations.
- Conducted exploratory data analysis to identify performance issues, historical trends, and financial exceptions.
- Developed an interactive four-page Power BI dashboard with dynamic filtering, drill-down functionality, and historical comparisons.
- Formulated business recommendations based on analytical findings.

## Key Findings

- **Fulfilment inefficiency:** 57.31% of non-canceled orders were delivered late, with First Class recording a 100% late delivery rate.
- **Persistent operational issues:** Annual late delivery rates remained above 57% throughout 2015–2017.
- **Financial performance:** Analyzed $14.48 million in net sales and $1.78 million in profit across 28,965 qualifying orders.
- **Sales performance:** Identified a 78.79% decline in units sold between Q3 and Q4 2017, alongside a 219.26% increase in net sales per unit.
- **Financial and operational relationship:** Identified $8.26 million in net sales associated with late deliveries.
- **Product profitability:** Identified six products generating combined net losses of approximately $2,458.

## Power BI Dashboard

The dashboard consists of four interconnected reporting pages with synchronized reporting filters and interactive visualizations.

### 1. Executive Overview

Provides a high-level overview of financial and operational performance, including year-over-year comparisons and historical sales trends.

![Executive Overview](images/Supply_Chain_Dashboard_ss1.png)

### 2. Fulfilment Performance

Evaluates delivery reliability, shipping durations, scheduling variances, and historical performance across shipping modes.

![Fulfilment Performance](images/Supply_Chain_Dashboard_ss2.png)

### 3. Sales Performance

Examines purchasing trends, departmental sales, product revenue concentration, and average order value.

![Sales Performance](images/Supply_Chain_Dashboard_ss3.png)

### 4. Profitability & Loss Analysis

Evaluates historical profitability, financial exceptions, loss-making products, and profit margins across shipping performance categories.

![Profitability and Loss Analysis](images/Supply_Chain_Dashboard_ss4.png)

## Business Recommendations

- Investigate persistent shipping delays and reassess shipping commitments where operational capabilities cannot meet existing schedules.
- Reduce dependence on individual high-revenue products by evaluating opportunities for product diversification.
- Investigate the cost structures and pricing strategies of consistently unprofitable products.
- Monitor financial performance alongside operational efficiency when evaluating shipping services.
- Investigate the significant changes in purchasing patterns observed during late 2017 before making strategic decisions.

## Project Documentation

Detailed documentation covering project planning, data preparation, database design, exploratory analysis, business rules, findings, recommendations, and dashboard development is available below.

- [Project Planning](docs/Project_Planning.md)
- [Full Project Documentation](docs/data_documentation.md)
- [Python and SQL Implementation](python/)

## Data Source and Limitations

This project uses the DataCo Supply Chain Dataset.

The original dataset, processed datasets, generated database, and Power BI file containing imported data are excluded from this repository to respect dataset redistribution restrictions.

Financial analysis is limited to non-canceled orders with COMPLETE or CLOSED statuses. These statuses are used as a proxy for finalized transactions.

The dataset also contains significant changes in order composition during late 2017 and partial-year data for 2018. These limitations were considered throughout the analysis.

The findings represent observed relationships within the dataset and do not establish causation.

## Author

Ahmad Elsaad
