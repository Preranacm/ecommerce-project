import sqlite3
import csv

conn = sqlite3.connect("ecommerce.db")
cur = conn.cursor()

# Create tables
cur.execute("""CREATE TABLE IF NOT EXISTS customers(
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT,
    phone TEXT
)""")

cur.execute("""CREATE TABLE IF NOT EXISTS products(
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    price REAL
)""")

cur.execute("""CREATE TABLE IF NOT EXISTS orders(
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_id INTEGER,
    quantity INTEGER
)""")

cur.execute("""CREATE TABLE IF NOT EXISTS reviews(
    review_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_id INTEGER,
    rating INTEGER,
    comment TEXT
)""")

cur.execute("""CREATE TABLE IF NOT EXISTS payments(
    payment_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    amount REAL,
    method TEXT
)""")

# Helper function
def load_csv(table, file):
    with open(file, "r") as f:
        dr = csv.DictReader(f)
        cols = ",".join(dr.fieldnames)
        qmarks = ",".join("?" * len(dr.fieldnames))
        for row in dr:
            values = tuple(row.values())
            cur.execute(f"INSERT INTO {table} ({cols}) VALUES ({qmarks})", values)

load_csv("customers", "customers.csv")
load_csv("products", "products.csv")
load_csv("orders", "orders.csv")
load_csv("reviews", "reviews.csv")
load_csv("payments", "payments.csv")

conn.commit()
conn.close()

print("Data loaded into SQLite database!")
