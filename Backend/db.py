"""
db.py - MongoDB Atlas Connection & Collection Setup
E-Commerce Application Database Layer using PyMongo
"""

from pymongo import MongoClient

# ─── MongoDB Connection Configuration ─────────────────────────────────────────
import os
import sys
from dotenv import load_dotenv

# Load variables from .env file
dotenv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env')
load_dotenv(dotenv_path)

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME", "ecommerce_db")

# Fallback mechanism for development:
if not MONGO_URI or "<username>" in MONGO_URI or "<cluster>" in MONGO_URI:
    print("[Warning] Valid MONGO_URI not found in .env or contains placeholders. Falling back to local MongoDB.")
    MONGO_URI = "mongodb://localhost:27017/"

# Create client with a short timeout to prevent application from freezing on import if server is down
try:
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000) # Increased timeout to 5s for remote Atlas clusters
    db = client[DB_NAME]
except Exception as e:
    print(f"[Error] Failed to initialize MongoDB Client: {e}")
    client = None
    db = None

# ─── Collection References ────────────────────────────────────────────────────
if db is not None:
    customers_col = db["customers"]
    categories_col = db["categories"]
    products_col = db["products"]
    cart_col = db["cart"]
    orders_col = db["orders"]
    counters_col = db["counters"]
else:
    customers_col = None
    categories_col = None
    products_col = None
    cart_col = None
    orders_col = None
    counters_col = None



# ─── Auto-Increment Helper ───────────────────────────────────────────────────
def get_next_id(counter_name):
    """
    Generates auto-incrementing IDs for each collection.
    Uses a 'counters' collection to track the last used ID.
    """
    counter = counters_col.find_one_and_update(
        {"_id": counter_name},
        {"$inc": {"seq": 1}},
        upsert=True,
        return_document=True
    )
    return counter["seq"]


# ─── Initialize Counters ─────────────────────────────────────────────────────
def init_counters():
    """Initialize counter sequences if they don't exist."""
    if counters_col is None:
        print("[Warning] Cannot initialize counters because MongoDB is not connected.")
        return
    defaults = {
        "customer_id": 100,
        "category_id": 200,
        "product_id": 300,
        "cart_id": 400,
        "order_id": 500,
    }
    try:
        for name, start_val in defaults.items():
            if not counters_col.find_one({"_id": name}):
                counters_col.insert_one({"_id": name, "seq": start_val})
    except Exception as e:
        print(f"[Warning] Failed to initialize counters: {e}")



# ─── Seed Sample Data ────────────────────────────────────────────────────────
def seed_data():
    """
    Seeds the database with sample testing data.
    Only inserts if collections are empty.
    """

    # Seed Customers
    if customers_col.count_documents({}) == 0:
        customers_col.insert_many([
            {
                "customer_id": 101,
                "full_name": "Rahul Sharma",
                "email": "rahul@gmail.com",
                "phone": "9876543210",
                "address": "Hyderabad",
                "password": "rahul123"
            },
            {
                "customer_id": 102,
                "full_name": "Priya Patel",
                "email": "priya@gmail.com",
                "phone": "9876543211",
                "address": "Mumbai",
                "password": "priya123"
            },
            {
                "customer_id": 103,
                "full_name": "Amit Kumar",
                "email": "amit@gmail.com",
                "phone": "9876543212",
                "address": "Delhi",
                "password": "amit123"
            }
        ])

    # Seed Categories
    if categories_col.count_documents({}) == 0:
        categories_col.insert_many([
            {
                "category_id": 201,
                "category_name": "Electronics",
                "description": "Mobiles, Laptops, Accessories"
            },
            {
                "category_id": 202,
                "category_name": "Fashion",
                "description": "Clothing, Shoes, Accessories"
            },
            {
                "category_id": 203,
                "category_name": "Home & Kitchen",
                "description": "Furniture, Appliances, Decor"
            },
            {
                "category_id": 204,
                "category_name": "Books",
                "description": "Fiction, Non-Fiction, Academic"
            },
            {
                "category_id": 205,
                "category_name": "Sports",
                "description": "Fitness, Outdoor, Team Sports"
            }
        ])

    # Seed Products
    if products_col.count_documents({}) == 0:
        products_col.insert_many([
            {
                "product_id": 301,
                "product_name": "Samsung Galaxy S25",
                "category": "Electronics",
                "brand": "Samsung",
                "price": 79999,
                "stock": 50,
                "image_url": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=400",
                "description": "Latest Samsung flagship smartphone with AI features"
            },
            {
                "product_id": 302,
                "product_name": "MacBook Air M3",
                "category": "Electronics",
                "brand": "Apple",
                "price": 114900,
                "stock": 30,
                "image_url": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=400",
                "description": "Ultra-thin laptop with Apple M3 chip"
            },
            {
                "product_id": 303,
                "product_name": "Sony WH-1000XM5",
                "category": "Electronics",
                "brand": "Sony",
                "price": 29990,
                "stock": 100,
                "image_url": "https://images.unsplash.com/photo-1618366712010-f4ae9c647dcb?w=400",
                "description": "Premium noise-cancelling wireless headphones"
            },
            {
                "product_id": 304,
                "product_name": "Nike Air Max 270",
                "category": "Fashion",
                "brand": "Nike",
                "price": 12995,
                "stock": 75,
                "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400",
                "description": "Iconic lifestyle sneakers with Air Max cushioning"
            },
            {
                "product_id": 305,
                "product_name": "Levi's 501 Original Jeans",
                "category": "Fashion",
                "brand": "Levi's",
                "price": 3999,
                "stock": 200,
                "image_url": "https://images.unsplash.com/photo-1542272604-787c3835535d?w=400",
                "description": "Classic straight-fit denim jeans"
            },
            {
                "product_id": 306,
                "product_name": "Dyson V15 Detect",
                "category": "Home & Kitchen",
                "brand": "Dyson",
                "price": 62900,
                "stock": 20,
                "image_url": "https://images.unsplash.com/photo-1558618666-fcd25c85f82e?w=400",
                "description": "Cordless vacuum with laser dust detection"
            },
            {
                "product_id": 307,
                "product_name": "Atomic Habits",
                "category": "Books",
                "brand": "James Clear",
                "price": 499,
                "stock": 500,
                "image_url": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400",
                "description": "Best-selling book on building good habits"
            },
            {
                "product_id": 308,
                "product_name": "Yoga Mat Premium",
                "category": "Sports",
                "brand": "Lifelong",
                "price": 1299,
                "stock": 150,
                "image_url": "https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=400",
                "description": "Anti-slip premium yoga mat, 6mm thickness"
            }
        ])

    # Seed Cart
    if cart_col.count_documents({}) == 0:
        cart_col.insert_one({
            "cart_id": 401,
            "customer_name": "Rahul Sharma",
            "product_name": "Samsung Galaxy S25",
            "quantity": 1,
            "price": 79999,
            "total_price": 79999
        })

    # Seed Orders
    if orders_col.count_documents({}) == 0:
        orders_col.insert_one({
            "order_id": 501,
            "customer_name": "Rahul Sharma",
            "order_date": "2026-07-15",
            "total_amount": 79999,
            "payment_method": "UPI",
            "payment_status": "Paid",
            "delivery_status": "Processing"
        })

    print("[Success] Sample data seeded successfully!")


# ─── Run on Import ────────────────────────────────────────────────────────────
init_counters()
