from faker import Faker
import csv
import random

fake = Faker()

def generate_customers(n=100):
    with open("customers.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["customer_id", "name", "email", "phone"])
        for i in range(n):
            writer.writerow([
                i+1,
                fake.name(),
                fake.email(),
                fake.phone_number()
            ])

def generate_products(n=50):
    with open("products.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["product_id", "product_name", "price"])
        for i in range(n):
            writer.writerow([
                i+1,
                fake.word(),
                round(random.uniform(10, 5000), 2)
            ])

def generate_orders(n=200):
    with open("orders.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["order_id", "customer_id", "product_id", "quantity"])
        for i in range(n):
            writer.writerow([
                i+1,
                random.randint(1, 100),
                random.randint(1, 50),
                random.randint(1, 5)
            ])

def generate_reviews(n=100):
    with open("reviews.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["review_id", "customer_id", "product_id", "rating", "comment"])
        for i in range(n):
            writer.writerow([
                i+1,
                random.randint(1, 100),
                random.randint(1, 50),
                random.randint(1, 5),
                fake.sentence()
            ])

def generate_payments(n=200):
    with open("payments.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["payment_id", "order_id", "amount", "method"])
        for i in range(n):
            writer.writerow([
                i+1,
                random.randint(1, 200),
                round(random.uniform(100, 5000), 2),
                random.choice(["UPI", "Card", "NetBanking"])
            ])

# Generate all 5 files
generate_customers()
generate_products()
generate_orders()
generate_reviews()
generate_payments()

print("Synthetic data generated!")
