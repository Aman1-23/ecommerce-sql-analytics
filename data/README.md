# Data

This folder is where the raw CSV files live locally. They are **not** committed to
the repository (see `.gitignore`) since the dataset is large and may be subject to
its own license/distribution terms.

Place the following files here before running `scripts/load_csv_to_mysql.py`:

| File | Description |
|---|---|
| `customers.csv` | Customer ID, city, state |
| `orders.csv` | Order ID, customer ID, purchase/delivery timestamps, order status |
| `order_items.csv` | Order ID, product ID, seller ID, price, freight value |
| `products.csv` | Product ID, category, dimensions/weight |
| `sellers.csv` | Seller ID, city, state |
| `payments.csv` | Order ID, payment type, installments, payment value |
| `delivery.csv` | Order ID, delivery status/dates |

This project was built against a Brazilian e-commerce style dataset (Olist-style schema).
If you're using a different source, just make sure the column names referenced in
`sql/queries.sql` match (or adjust the queries accordingly).
