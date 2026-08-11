import os
import random
import csv
from datetime import datetime, timedelta

# Seed for reproducibility
random.seed(42)

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Dataset")
os.makedirs(OUTPUT_DIR, exist_ok=True)
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "flipkart_transactions_jan_apr_2024.csv")

TOTAL_ROWS = 52000

# Date range: Jan 1, 2024 to Apr 30, 2024
START_DATE = datetime(2024, 1, 1)
END_DATE = datetime(2024, 4, 30)
TOTAL_DAYS = (END_DATE - START_DATE).days + 1

# Realistic Indian Geographic Data
REGIONS = {
    "North": [
        ("Delhi", "Delhi"), ("Noida", "Uttar Pradesh"), ("Lucknow", "Uttar Pradesh"),
        ("Jaipur", "Rajasthan"), ("Chandigarh", "Punjab"), ("Ludhiana", "Punjab"),
        ("Dehradun", "Uttarakhand"), ("Gurugram", "Haryana")
    ],
    "South": [
        ("Bengaluru", "Karnataka"), ("Chennai", "Tamil Nadu"), ("Hyderabad", "Telangana"),
        ("Kochi", "Kerala"), ("Coimbatore", "Tamil Nadu"), ("Mysuru", "Karnataka"),
        ("Visakhapatnam", "Andhra Pradesh")
    ],
    "West": [
        ("Mumbai", "Maharashtra"), ("Pune", "Maharashtra"), ("Ahmedabad", "Gujarat"),
        ("Surat", "Gujarat"), ("Nagpur", "Maharashtra"), ("Goa", "Goa")
    ],
    "East": [
        ("Kolkata", "West Bengal"), ("Bhubaneswar", "Odisha"), ("Patna", "Bihar"),
        ("Guwahati", "Assam"), ("Ranchi", "Jharkhand"), ("Siliguri", "West Bengal")
    ],
    "Central": [
        ("Bhopal", "Madhya Pradesh"), ("Indore", "Madhya Pradesh"), ("Raipur", "Chhattisgarh"),
        ("Gwalior", "Madhya Pradesh"), ("Jabalpur", "Madhya Pradesh")
    ]
}

# Categories, Sub-categories, Brands, Prices
CATEGORIES = {
    "Electronics": {
        "Mobiles & Tablets": [
            ("Apple iPhone 15", "Apple", 79900), ("Samsung Galaxy S24", "Samsung", 74999),
            ("OnePlus 12R", "OnePlus", 39999), ("Realme 12 Pro", "Realme", 23999),
            ("Xiaomi Redmi Note 13", "Xiaomi", 17999), ("Google Pixel 8", "Google", 62999)
        ],
        "Laptops & Computers": [
            ("MacBook Air M2", "Apple", 99900), ("HP Pavilion 15", "HP", 56990),
            ("Dell XPS 13", "Dell", 115000), ("Lenovo IdeaPad 3", "Lenovo", 38990),
            ("Asus TUF Gaming", "Asus", 64990)
        ],
        "Audio & Wearables": [
            ("boAt Airdopes 141", "boAt", 1299), ("Sony WH-1000XM5", "Sony", 26990),
            ("Noise ColorFit Pro 4", "Noise", 2499), ("JBL Flip 6 Speaker", "JBL", 9999),
            ("Boult Audio Z40", "Boult", 1199)
        ]
    },
    "Fashion": {
        "Men's Clothing": [
            ("Levi's Slim Fit Jeans", "Levi's", 2499), ("Allen Solly Casual Shirt", "Allen Solly", 1499),
            ("Nike Dri-FIT T-Shirt", "Nike", 1295), ("Puma Tracksuit", "Puma", 3499)
        ],
        "Women's Clothing": [
            ("Biba Anarkali Kurta", "Biba", 2999), ("Zara Oversized Top", "Zara", 1990),
            ("FabIndia Cotton Saree", "FabIndia", 3590), ("Forever 21 Denim Jacket", "Forever 21", 2299)
        ],
        "Footwear": [
            ("Adidas Running Shoes", "Adidas", 3999), ("Puma Sneakers", "Puma", 2799),
            ("Bata Leather Formal Shoes", "Bata", 1999), ("Crocs Classic Clogs", "Crocs", 2995)
        ]
    },
    "Home & Furniture": {
        "Furniture": [
            ("Godrej Interio Study Table", "Godrej Interio", 6500), ("Wakefit Ergonomic Chair", "Wakefit", 5999),
            ("Nilkamal Plastic Chairs Set", "Nilkamal", 2400), ("Wooden Street King Bed", "Wooden Street", 24999)
        ],
        "Home Decor & Kitchen": [
            ("Milton Thermosteel Bottle", "Milton", 899), ("Prestige Induction Cooktop", "Prestige", 2499),
            ("Hawkins Pressure Cooker 5L", "Hawkins", 2150), ("Philips LED Bulb Pack", "Philips", 499)
        ]
    },
    "Appliances": {
        "Large Appliances": [
            ("LG 260L Refrigerator", "LG", 24990), ("Samsung 7Kg Washing Machine", "Samsung", 16490),
            ("Daikin 1.5 Ton 5 Star AC", "Daikin", 37990), ("IFB Microwave Oven 23L", "IFB", 11490)
        ]
    },
    "Beauty & Personal Care": {
        "Skincare & Haircare": [
            ("Mamaearth Onion Hair Oil", "Mamaearth", 399), ("Nivea Soft Moisturizer 300ml", "Nivea", 349),
            ("L'Oreal Paris Hair Serum", "L'Oreal", 599), ("The Derma Co Vitamin C Serum", "The Derma Co", 649)
        ],
        "Grooming": [
            ("Philips Trimmer QT4011", "Philips", 1499), ("Gillette Mach3 Razor Set", "Gillette", 799)
        ]
    },
    "Books & Stationary": {
        "Books": [
            ("Atomic Habits by James Clear", "Penguin", 499), ("The Psychology of Money", "Jaico", 350),
            ("Ikigai: The Japanese Secret", "Random House", 399), ("Rich Dad Poor Dad", "Plata", 399)
        ]
    },
    "Toys & Baby Products": {
        "Toys & Games": [
            ("LEGO City Building Kit", "LEGO", 1999), ("Monopoly Board Game", "Hasbro", 999),
            ("Hot Wheels 5-Car Pack", "Mattel", 549), ("Pampers Baby Diapers Pack", "Pampers", 1199)
        ]
    }
}

PAYMENT_METHODS = ["UPI", "Credit Card", "Debit Card", "Net Banking", "Cash on Delivery", "EMI"]
ORDER_STATUSES = ["Delivered", "Delivered", "Delivered", "Delivered", "Shipped", "Processing", "Cancelled", "Returned"]
SELLERS = ["RetailNet", "SuperComNet", "TrueComRetail", "OmniTechRetail", "ClassicBrandsStore"]
WAREHOUSES = ["WH-Bhiwandi-MH", "WH-Gurugram-HR", "WH-Bengaluru-KA", "WH-Kolkata-WB", "WH-Hyderabad-TS"]

FIRST_NAMES = ["Aarav", "Ananya", "Rohan", "Priya", "Vikram", "Neha", "Rahul", "Sneha", "Aditya", "Kavya",
               "Siddharth", "Pooja", "Amit", "Divya", "Varun", "Meera", "Karan", "Ishita", "Yash", "Riya",
               "Arjun", "Tanvi", "Nikhil", "Shreya", "Deepak", "Swati", "Rajesh", "Ankita", "Manish", "Sunita"]
LAST_NAMES = ["Sharma", "Verma", "Gupta", "Patel", "Mehta", "Singh", "Kumar", "Reddy", "Nair", "Joshi",
              "Rao", "Shah", "Deshmukh", "Chowdhury", "Bose", "Das", "Mukherjee", "Agarwal", "Bhat", "Iyer"]

def generate_data():
    print(f"[Generator] Generating {TOTAL_ROWS} transactions for Jan 2024 - Apr 2024...")
    rows = []

    # Generate 4000 unique customer profiles
    customers = []
    for c_idx in range(1, 4001):
        cid = f"CUST{c_idx:06d}"
        cname = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
        gender = random.choice(["Male", "Female"])
        age = random.choices([random.randint(18, 24), random.randint(25, 34), random.randint(35, 45), random.randint(46, 65)], weights=[20, 45, 25, 10])[0]
        region = random.choice(list(REGIONS.keys()))
        city, state = random.choice(REGIONS[region])
        customers.append((cid, cname, gender, age, city, state, region))

    for i in range(1, TOTAL_ROWS + 1):
        order_id = f"OD2024{i:06d}"
        
        # Date distribution across Jan-Apr 2024
        day_offset = random.randint(0, TOTAL_DAYS - 1)
        order_date = START_DATE + timedelta(days=day_offset)

        # Select Customer
        cid, cname, gender, age, city, state, region = random.choice(customers)

        # Select Category, Subcategory, Product
        cat = random.choice(list(CATEGORIES.keys()))
        sub_cat = random.choice(list(CATEGORIES[cat].keys()))
        p_name, brand, unit_price = random.choice(CATEGORIES[cat][sub_cat])
        pid = f"PRD{abs(hash(p_name)) % 100000:05d}"

        quantity = random.choices([1, 2, 3, 4], weights=[70, 20, 7, 3])[0]
        discount_pct = random.choices([0, 5, 10, 15, 20, 25, 30, 40, 50], weights=[15, 20, 25, 15, 10, 8, 4, 2, 1])[0]
        
        gross_amount = round(unit_price * quantity, 2)
        discount_amount = round(gross_amount * (discount_pct / 100.0), 2)
        shipping_cost = 0 if gross_amount > 500 else random.choice([40, 70, 100])
        final_amount = round(gross_amount - discount_amount + shipping_cost, 2)
        
        # Profit Margin (15% to 35% base margin)
        profit_margin = random.uniform(0.12, 0.32) - (discount_pct / 200.0)
        profit = round(final_amount * profit_margin, 2)

        payment_method = random.choices(PAYMENT_METHODS, weights=[35, 25, 15, 10, 10, 5])[0]
        order_status = random.choice(ORDER_STATUSES)

        # Delivery logic
        if order_status in ["Delivered", "Returned"]:
            del_days = random.randint(1, 7)
            del_date = (order_date + timedelta(days=del_days)).strftime("%Y-%m-%d")
            del_status = "Delivered" if order_status == "Delivered" else "Returned to Warehouse"
            rating = random.choices([5, 4, 3, 2, 1], weights=[45, 35, 10, 6, 4])[0] if order_status == "Delivered" else random.choice([1, 2])
        elif order_status == "Shipped":
            del_days = random.randint(2, 5)
            del_date = (order_date + timedelta(days=del_days)).strftime("%Y-%m-%d")
            del_status = "In Transit"
            rating = ""
        elif order_status == "Processing":
            del_date = ""
            del_status = "Pending Dispatch"
            rating = ""
        else: # Cancelled
            del_date = ""
            del_status = "Cancelled"
            rating = ""

        seller = random.choice(SELLERS)
        warehouse = random.choice(WAREHOUSES)

        rows.append({
            "Order_ID": order_id,
            "Order_Date": order_date.strftime("%Y-%m-%d"),
            "Delivery_Date": del_date,
            "Customer_ID": cid,
            "Customer_Name": cname,
            "Gender": gender,
            "Age": age,
            "City": city,
            "State": state,
            "Region": region,
            "Product_ID": pid,
            "Product_Name": p_name,
            "Category": cat,
            "Sub_Category": sub_cat,
            "Brand": brand,
            "Quantity": quantity,
            "Unit_Price": unit_price,
            "Discount_Percentage": discount_pct,
            "Discount_Amount": discount_amount,
            "Shipping_Cost": shipping_cost,
            "Payment_Method": payment_method,
            "Order_Status": order_status,
            "Delivery_Status": del_status,
            "Rating": rating,
            "Seller": seller,
            "Warehouse": warehouse,
            "Final_Amount": final_amount,
            "Profit": profit
        })

    # Save to CSV
    fieldnames = list(rows[0].keys())
    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"[Generator] Successfully created {len(rows)} rows at {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_data()
