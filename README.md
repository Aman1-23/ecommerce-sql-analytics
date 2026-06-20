# 🛒 E-Commerce Analytics: SQL + Python End-to-End Pipeline

An end-to-end e-commerce analytics project — from raw CSVs to a MySQL database, through
SQL-driven business analysis in Python, to dashboard-ready insights.

![Project Architecture](docs/architecture-diagram.png)

---

## 📌 Overview

This project simulates a real-world analytics workflow for an e-commerce business. Raw
transactional data (customers, orders, products, payments, deliveries) is loaded into a
normalized MySQL database, then queried and analyzed with SQL + Python to answer 15
business questions across three levels of complexity — basic aggregations, grouped
intermediate metrics, and advanced window-function analytics (moving averages, cohort
retention, YoY growth, top-customer ranking).

## 🧱 Tech Stack

| Layer | Tools |
|---|---|
| Data Loading | Python, Pandas, MySQL Connector |
| Database | MySQL |
| Analysis | SQL (Joins, CTEs, Window Functions), Pandas |
| Visualization | Matplotlib, Seaborn |
| Dashboard | Power BI |

## 📂 Repository Structure

```
.
├── data/                        # Raw CSV files (not committed — see data/README.md)
├── docs/
│   └── architecture-diagram.png # End-to-end project flow diagram
├── notebooks/
│   └── ecommerce_sql_analysis.ipynb   # Full analysis: SQL queries + Python visualizations
├── scripts/
│   └── load_csv_to_mysql.py     # Loads CSVs into MySQL (auto type inference + bulk insert)
├── sql/
│   └── queries.sql              # All 15 business queries as standalone, reusable SQL
├── .env.example                 # Template for DB credentials
├── requirements.txt
└── README.md
```

## 🔄 Project Flow

1. **Data Sources** — Raw CSVs: `customers`, `orders`, `sales`, `products`, `delivery`, `payments`
2. **Data Loading** — `scripts/load_csv_to_mysql.py` reads each CSV, infers column types, and
   bulk-loads it into MySQL
3. **Database** — Normalized tables stored in MySQL
4. **Data Exploration** — Data overview, quality checks, missing values, duplicates (Pandas)
5. **SQL Analysis** — Joins, CTEs, window functions, aggregations for business metrics
6. **Key Analytical Outputs** — Sales & revenue, customer, product, seller, time-series, and
   advanced cohort/ranking analytics
7. **Visualization** — Matplotlib / Seaborn charts in the notebook
8. **Dashboard** — Power BI dashboard built on top of the query outputs
9. **Business Insights** — Top categories, high-value customers, top sellers, seasonality
10. **Outcome** — Data-driven recommendations for business growth

## ❓ Business Questions Answered

**Basic**
1. Unique cities where customers are located
2. Number of orders placed in 2017
3. Total sales per category
4. % of orders paid in installments
5. Customers per state

**Intermediate**
1. Orders per month in 2018
2. Average products per order, by customer city
3. % of total revenue per product category
4. Correlation between product price and purchase frequency
5. Total revenue per seller, ranked

**Advanced**
1. Moving average of order values per customer
2. Cumulative monthly sales per year
3. Year-over-year sales growth rate
4. 6-month customer retention rate
5. Top 3 customers by spend, per year

Full SQL for every question is in [`sql/queries.sql`](sql/queries.sql); the notebook
in [`notebooks/ecommerce_sql_analysis.ipynb`](notebooks/ecommerce_sql_analysis.ipynb) runs
each query live against MySQL and visualizes the results.

## 🚀 Getting Started

### 1. Clone and install dependencies
```bash
git clone https://github.com/<your-username>/ecommerce-sql-analytics.git
cd ecommerce-sql-analytics
pip install -r requirements.txt
```

### 2. Set up MySQL credentials
```bash
cp .env.example .env
# edit .env with your local MySQL host/user/password/database
```

### 3. Add your data
Place the source CSVs in `data/` (see [`data/README.md`](data/README.md) for the expected
files and schema).

### 4. Load the data into MySQL
```bash
python scripts/load_csv_to_mysql.py
```

### 5. Run the analysis
```bash
jupyter notebook notebooks/ecommerce_sql_analysis.ipynb
```

## 📊 Dashboard

Query outputs from this project feed a Power BI dashboard with KPI cards plus Revenue,
Customer, Product, Seller, and Time-Series views — built on top of the same metrics
computed in `sql/queries.sql`.

## 📝 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
