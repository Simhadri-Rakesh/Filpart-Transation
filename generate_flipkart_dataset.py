"""
Flipkart-Style E-commerce Transactions Dataset Generator
----------------------------------------------------------
Generates a synthetic, realistic e-commerce transactions dataset
with 62,000 rows and 27 columns for use in a data analytics
portfolio project (Phase 1: Dataset Generation & Validation).

Author: Vamshi Krishna
"""

import csv
import random
import uuid
from datetime import datetime, timedelta
from faker import Faker

fake = Faker("en_IN")
Faker.seed(42)
random.seed(42)

TOTAL_ROWS = 62000

# ---------------------------------------------------------------------------
# Reference / lookup data
# ---------------------------------------------------------------------------

INDIAN_STATES_CITIES = {
    "Telangana": ["Hyderabad", "Warangal", "Mahabubnagar", "Nizamabad", "Karimnagar"],
    "Andhra Pradesh": ["Vijayawada", "Visakhapatnam", "Tirupati", "Guntur"],
    "Maharashtra": ["Mumbai", "Pune", "Nagpur", "Nashik"],
    "Karnataka": ["Bengaluru", "Mysuru", "Hubli", "Mangaluru"],
    "Delhi": ["New Delhi", "Dwarka", "Rohini", "Saket"],
    "Tamil Nadu": ["Chennai", "Coimbatore", "Madurai", "Trichy"],
    "Punjab": ["Ludhiana", "Amritsar", "Jalandhar", "Patiala"],
    "West Bengal": ["Kolkata", "Howrah", "Siliguri", "Durgapur"],
    "Gujarat": ["Ahmedabad", "Surat", "Vadodara", "Rajkot"],
    "Uttar Pradesh": ["Lucknow", "Noida", "Kanpur", "Varanasi"],
    "Rajasthan": ["Jaipur", "Jodhpur", "Udaipur", "Kota"],
    "Kerala": ["Kochi", "Thiruvananthapuram", "Kozhikode", "Kollam"],
    "Bihar": ["Patna", "Gaya", "Bhagalpur"],
    "Haryana": ["Gurugram", "Faridabad", "Panipat"],
    "Madhya Pradesh": ["Bhopal", "Indore", "Jabalpur"],
}

CATEGORY_TREE = {
    "Electronics": {
        "sub": ["Smartphones", "Laptops", "Headphones", "Smartwatches", "Cameras", "Tablets"],
        "brands": ["Samsung", "Apple", "OnePlus", "Xiaomi", "boAt", "Sony", "Dell", "HP", "Lenovo", "realme"],
        "price": (999, 120000),
    },
    "Fashion": {
        "sub": ["Men's Clothing", "Women's Clothing", "Footwear", "Watches", "Bags", "Jewellery"],
        "brands": ["Roadster", "H&M", "Puma", "Nike", "Levis", "Fossil", "Titan", "Allen Solly", "US Polo"],
        "price": (299, 8000),
    },
    "Home & Furniture": {
        "sub": ["Furniture", "Kitchenware", "Home Decor", "Bedding", "Lighting"],
        "brands": ["Nilkamal", "Godrej Interio", "Prestige", "Pigeon", "Wakefit", "Urban Ladder"],
        "price": (399, 45000),
    },
    "Appliances": {
        "sub": ["Refrigerators", "Washing Machines", "Air Conditioners", "Microwaves", "Fans"],
        "brands": ["LG", "Samsung", "Whirlpool", "Voltas", "Bajaj", "Havells", "IFB"],
        "price": (2500, 65000),
    },
    "Books": {
        "sub": ["Fiction", "Non-Fiction", "Academic", "Children's Books", "Comics"],
        "brands": ["Penguin", "HarperCollins", "Scholastic", "Rupa Publications", "Bloomsbury"],
        "price": (99, 1999),
    },
    "Beauty & Personal Care": {
        "sub": ["Skincare", "Haircare", "Makeup", "Fragrances", "Grooming"],
        "brands": ["Lakme", "Nivea", "Mamaearth", "L'Oreal", "Dove", "Gillette", "Nykaa"],
        "price": (99, 3500),
    },
    "Sports & Fitness": {
        "sub": ["Fitness Equipment", "Cricket", "Cycling", "Yoga", "Sportswear"],
        "brands": ["Nivia", "Cosco", "Decathlon", "Yonex", "SG", "Reebok"],
        "price": (199, 25000),
    },
    "Toys & Baby Products": {
        "sub": ["Toys", "Baby Care", "Baby Gear", "Educational Toys"],
        "brands": ["Fisher-Price", "Hot Wheels", "LEGO", "Chicco", "Himalaya", "Funskool"],
        "price": (149, 6000),
    },
    "Grocery": {
        "sub": ["Staples", "Snacks", "Beverages", "Dairy", "Personal Hygiene"],
        "brands": ["Tata", "Amul", "Nestle", "ITC", "Britannia", "Patanjali"],
        "price": (29, 1200),
    },
}

PAYMENT_METHODS = ["UPI", "Credit Card", "Debit Card", "Net Banking", "Cash on Delivery", "EMI", "Flipkart Pay Later"]
PAYMENT_WEIGHTS = [30, 18, 15, 10, 17, 6, 4]

ORDER_STATUSES = ["Delivered", "Shipped", "Cancelled", "Returned", "Pending", "Processing"]
STATUS_WEIGHTS = [62, 12, 9, 8, 5, 4]

GENDERS = ["Male", "Female", "Other"]
GENDER_WEIGHTS = [48, 49, 3]

START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2025, 12, 31)


def random_date(start, end):
    delta = end - start
    random_days = random.randint(0, delta.days)
    return start + timedelta(days=random_days)


def weighted_choice(options, weights):
    return random.choices(options, weights=weights, k=1)[0]


# ---------------------------------------------------------------------------
# Pre-generate a pool of customers so repeat customers occur naturally
# ---------------------------------------------------------------------------

NUM_CUSTOMERS = 18000

customers = []
for i in range(1, NUM_CUSTOMERS + 1):
    state = random.choice(list(INDIAN_STATES_CITIES.keys()))
    city = random.choice(INDIAN_STATES_CITIES[state])
    gender = weighted_choice(GENDERS, GENDER_WEIGHTS)
    first = fake.first_name_male() if gender == "Male" else fake.first_name_female()
    last = fake.last_name()
    customers.append({
        "customer_id": f"CUST{i:06d}",
        "customer_name": f"{first} {last}",
        "customer_email": f"{first.lower()}.{last.lower()}{random.randint(1,999)}@{random.choice(['gmail.com','yahoo.com','outlook.com','rediffmail.com'])}",
        "customer_age": random.randint(18, 65),
        "customer_gender": gender,
        "customer_city": city,
        "customer_state": state,
        "customer_pincode": fake.postcode(),
        "is_prime_member": random.choices(["Yes", "No"], weights=[35, 65], k=1)[0],
    })

# ---------------------------------------------------------------------------
# Pre-generate a pool of products
# ---------------------------------------------------------------------------

NUM_PRODUCTS = 3500

products = []
pid = 1
for category, meta in CATEGORY_TREE.items():
    # distribute products across categories roughly evenly
    per_cat = NUM_PRODUCTS // len(CATEGORY_TREE)
    for _ in range(per_cat):
        sub_category = random.choice(meta["sub"])
        brand = random.choice(meta["brands"])
        low, high = meta["price"]
        unit_price = round(random.uniform(low, high), 2)
        product_name = f"{brand} {sub_category[:-1] if sub_category.endswith('s') else sub_category} {fake.word().capitalize()} {random.choice(['Pro','Max','Plus','Lite','Classic','Edition','Series'])}"
        products.append({
            "product_id": f"PROD{pid:06d}",
            "product_name": product_name,
            "category": category,
            "sub_category": sub_category,
            "brand": brand,
            "unit_price": unit_price,
        })
        pid += 1

# ---------------------------------------------------------------------------
# Generate transactions
# ---------------------------------------------------------------------------

COLUMNS = [
    "order_id", "customer_id", "customer_name", "customer_email", "customer_age",
    "customer_gender", "customer_city", "customer_state", "customer_pincode",
    "product_id", "product_name", "category", "sub_category", "brand",
    "unit_price", "discount_percent", "discount_amount", "final_price",
    "quantity", "total_amount", "payment_method", "order_date",
    "delivery_date", "delivery_days", "order_status", "rating", "is_prime_member",
]

assert len(COLUMNS) == 27, f"Expected 27 columns, got {len(COLUMNS)}"

rows = []
for i in range(1, TOTAL_ROWS + 1):
    customer = random.choice(customers)
    product = random.choice(products)

    order_date = random_date(START_DATE, END_DATE)
    quantity = random.choices([1, 2, 3, 4, 5], weights=[60, 22, 10, 5, 3], k=1)[0]

    discount_percent = random.choices(
        [0, 5, 10, 15, 20, 25, 30, 40, 50],
        weights=[15, 15, 18, 15, 13, 10, 7, 5, 2],
        k=1,
    )[0]
    unit_price = product["unit_price"]
    discount_amount = round(unit_price * (discount_percent / 100), 2)
    final_price = round(unit_price - discount_amount, 2)
    total_amount = round(final_price * quantity, 2)

    order_status = weighted_choice(ORDER_STATUSES, STATUS_WEIGHTS)

    if order_status in ("Delivered", "Returned"):
        delivery_days = random.randint(1, 12)
        delivery_date = order_date + timedelta(days=delivery_days)
        if delivery_date > END_DATE + timedelta(days=15):
            delivery_date = order_date + timedelta(days=random.randint(1, 5))
        rating = random.choices([1, 2, 3, 4, 5], weights=[4, 6, 15, 35, 40], k=1)[0]
    elif order_status == "Shipped":
        delivery_days = random.randint(1, 7)
        delivery_date = order_date + timedelta(days=delivery_days)
        rating = ""
    elif order_status == "Cancelled":
        delivery_days = ""
        delivery_date = ""
        rating = ""
    else:  # Pending, Processing
        delivery_days = ""
        delivery_date = ""
        rating = ""

    payment_method = weighted_choice(PAYMENT_METHODS, PAYMENT_WEIGHTS)
    if order_status == "Cancelled" and payment_method == "Cash on Delivery":
        payment_method = "UPI"  # COD orders don't usually show as "paid" before cancel; small realism tweak

    rows.append({
        "order_id": f"ORD{i:07d}",
        "customer_id": customer["customer_id"],
        "customer_name": customer["customer_name"],
        "customer_email": customer["customer_email"],
        "customer_age": customer["customer_age"],
        "customer_gender": customer["customer_gender"],
        "customer_city": customer["customer_city"],
        "customer_state": customer["customer_state"],
        "customer_pincode": customer["customer_pincode"],
        "product_id": product["product_id"],
        "product_name": product["product_name"],
        "category": product["category"],
        "sub_category": product["sub_category"],
        "brand": product["brand"],
        "unit_price": unit_price,
        "discount_percent": discount_percent,
        "discount_amount": discount_amount,
        "final_price": final_price,
        "quantity": quantity,
        "total_amount": total_amount,
        "payment_method": payment_method,
        "order_date": order_date.strftime("%Y-%m-%d"),
        "delivery_date": delivery_date.strftime("%Y-%m-%d") if delivery_date else "",
        "delivery_days": delivery_days,
        "order_status": order_status,
        "rating": rating,
        "is_prime_member": customer["is_prime_member"],
    })

# Inject a small, controlled amount of realistic messiness (missing values,
# useful for a portfolio project that wants to demonstrate data cleaning)
MESSY_FRACTION = 0.015  # 1.5% of rows get a missing rating or email quirk
for row in random.sample(rows, int(TOTAL_ROWS * MESSY_FRACTION)):
    if row["order_status"] in ("Delivered", "Returned") and random.random() < 0.5:
        row["rating"] = ""  # missing rating despite delivery
    else:
        row["customer_email"] = ""  # missing email

# ---------------------------------------------------------------------------
# Write CSV
# ---------------------------------------------------------------------------

OUTPUT_PATH = "flipkart_transactions_dataset.csv"

with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=COLUMNS)
    writer.writeheader()
    writer.writerows(rows)

print(f"Generated {len(rows)} rows x {len(COLUMNS)} columns -> {OUTPUT_PATH}")
