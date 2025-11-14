import sqlite3

conn = sqlite3.connect("ecommerce.db")
cur = conn.cursor()

query = """
SELECT 
    customers.name,
    products.product_name,
    orders.quantity,
    payments.amount,
    payments.method
FROM customers
JOIN orders ON customers.customer_id = orders.customer_id
JOIN products ON orders.product_id = products.product_id
JOIN payments ON orders.order_id = payments.order_id
LIMIT 10;
"""

for row in cur.execute(query):
    print(row)

conn.close()
