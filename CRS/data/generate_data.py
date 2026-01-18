import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

NUM_ORDERS = 10000
NUM_USERS = 2500

PRODUCT_CATEGORIES = ["Shoes", "Clothing", "Electronics", "Accessories"]
PAYMENT_METHODS = ["COD", "PREPAID"]
PINCODES = ["560001", "560037", "560045", "110001", "400001"]

RETURN_REASONS = ["SIZE_ISSUE", "NOT_AS_EXPECTED", "DEFECTIVE"]

orders = []

start_date = datetime(2024, 1, 1)

for order_id in range(1, NUM_ORDERS + 1):
    customer_id = random.randint(1, NUM_USERS)
    phone = f"9{random.randint(100000000, 999999999)}"
    order_date = start_date + timedelta(days=random.randint(0, 120))
    product = random.choice(PRODUCT_CATEGORIES)
    payment = random.choices(PAYMENT_METHODS, weights=[65, 35])[0]
    pincode = random.choice(PINCODES)

    order_value = random.randint(800, 6000)

    # COD risk logic
    rto_probability = 0.05

    if payment == "COD":
        rto_probability += 0.15
    if product == "Shoes":
        rto_probability += 0.10
    if order_value > 3000:
        rto_probability += 0.10

    is_rto = random.random() < rto_probability

    order_status = "RTO" if is_rto else "DELIVERED"

    is_returned = False
    return_reason = "NA"

    if order_status == "DELIVERED" and product == "Shoes":
        if random.random() < 0.20:
            is_returned = True
            return_reason = random.choice(RETURN_REASONS)

    orders.append([
        order_id,
        customer_id,
        phone,
        order_date.date(),
        order_value,
        pincode,
        product,
        payment,
        order_status,
        is_returned,
        return_reason
    ])

orders_df = pd.DataFrame(orders, columns=[
    "order_id",
    "customer_id",
    "customer_phone",
    "order_date",
    "order_value",
    "pincode",
    "product_category",
    "payment_method",
    "order_status",
    "is_returned",
    "return_reason"
])

orders_df.to_csv("CRS/data/orders.csv", index=False)

# -------- USER LEVEL DATA --------

user_summary = orders_df.groupby("customer_id").agg(
    customer_phone=("customer_phone", "first"),
    total_orders=("order_id", "count"),
    total_cod_orders=("payment_method", lambda x: (x == "COD").sum()),
    total_cod_rto=("order_status", lambda x: (x == "RTO").sum()),
    total_returns=("is_returned", "sum"),
    first_order_date=("order_date", "min"),
    last_order_date=("order_date", "max")
).reset_index()

user_summary.to_csv("CRS/data/user_orders.csv", index=False)

print("✅ orders.csv and user_orders.csv generated successfully")
