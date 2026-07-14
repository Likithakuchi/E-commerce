"""
seed_apparel.py - Script to seed premium, realistic women's and girls' clothing items.
Connects to MongoDB Atlas using the connection string from .env.
"""

import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Load connection settings
dotenv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env')
load_dotenv(dotenv_path)

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME", "ecommerce_db")

if not MONGO_URI:
    print("[Error] MONGO_URI not found in .env. Please configure it first.")
    exit(1)

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
products_col = db["products"]
counters_col = db["counters"]

# Define realistic women's and girls' clothing products
apparel_products = [
    # ─── WOMEN'S APPAREL ──────────────────────────────────────────────────────
    {
        "product_id": 401,
        "product_name": "FabIndia Silk Banarasi Saree",
        "category": "Fashion",
        "brand": "FabIndia",
        "price": 14999.0,
        "stock": 15,
        "image_url": "https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=400",
        "description": "Exquisite handwoven Banarasi silk saree featuring intricate gold zari borders and a rich pallu."
    },
    {
        "product_id": 402,
        "product_name": "Biba Floral Print Anarkali Suit Set",
        "category": "Fashion",
        "brand": "Biba",
        "price": 5999.0,
        "stock": 30,
        "image_url": "https://images.unsplash.com/photo-1583391733956-3750e0ff4e8b?w=400",
        "description": "Elegant cotton Anarkali kurta set with traditional hand-block floral prints, complete with matching dupatta and trousers."
    },
    {
        "product_id": 403,
        "product_name": "Zara Linen Summer Midi Dress",
        "category": "Fashion",
        "brand": "Zara",
        "price": 3990.0,
        "stock": 45,
        "image_url": "https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=400",
        "description": "Breathable 100% linen midi dress with a square neckline, adjustable straps, and side slits."
    },
    {
        "product_id": 404,
        "product_name": "Global Desi Embroidered Georgette Kurti",
        "category": "Fashion",
        "brand": "Global Desi",
        "price": 2499.0,
        "stock": 60,
        "image_url": "https://images.unsplash.com/photo-1609357518652-6cf0416f0cbe?w=400",
        "description": "Chic georgette A-line kurti decorated with traditional boho-chic embroidery and dynamic tassel ties."
    },
    {
        "product_id": 405,
        "product_name": "Levi's Women's High-Waisted Skinny Jeans",
        "category": "Fashion",
        "brand": "Levi's",
        "price": 3299.0,
        "stock": 80,
        "image_url": "https://images.unsplash.com/photo-1541099649105-f69ad21f3246?w=400",
        "description": "Ultra-flattering high-rise skinny denim jeans with built-in stretch recovery technology."
    },
    {
        "product_id": 406,
        "product_name": "H&M Oversized Knit Cardigan",
        "category": "Fashion",
        "brand": "H&M",
        "price": 2299.0,
        "stock": 50,
        "image_url": "https://images.unsplash.com/photo-1584273186191-c35074d285a6?w=400",
        "description": "Soft knit cardigan featuring rib-knit V-neck, buttons down the front, and low drop-shoulders."
    },
    {
        "product_id": 407,
        "product_name": "Only Women's Leather Biker Jacket",
        "category": "Fashion",
        "brand": "Only",
        "price": 4999.0,
        "stock": 25,
        "image_url": "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=400",
        "description": "Classic black faux-leather biker jacket with asymmetrical zip closure and silver metal hardware accents."
    },
    {
        "product_id": 408,
        "product_name": "Mango Satin Wrap Evening Gown",
        "category": "Fashion",
        "brand": "Mango",
        "price": 7990.0,
        "stock": 20,
        "image_url": "https://images.unsplash.com/photo-1566174053879-31528523f8ae?w=400",
        "description": "Stunning liquid-satin wrap dress with a V-neckline, long sleeves, and a flowing flared hem."
    },
    {
        "product_id": 409,
        "product_name": "W for Woman Cotton Palazzo Pants",
        "category": "Fashion",
        "brand": "W",
        "price": 1499.0,
        "stock": 100,
        "image_url": "https://images.unsplash.com/photo-1509551388413-e18d0ac5d495?w=400",
        "description": "Super-soft wide-leg solid white cotton palazzos, featuring elasticated waistband and drawstring tie."
    },
    {
        "product_id": 410,
        "product_name": "Vero Moda Floral Pleated Skirt",
        "category": "Fashion",
        "brand": "Vero Moda",
        "price": 2999.0,
        "stock": 40,
        "image_url": "https://images.unsplash.com/photo-1583496661160-fb48862c4a4e?w=400",
        "description": "Vibrant pleated accordion skirt in a light georgette fabric, features retro botanical patterns."
    },

    # ─── GIRLS' APPAREL ───────────────────────────────────────────────────────
    {
        "product_id": 411,
        "product_name": "Liliput Girls' Floral Party Dress",
        "category": "Fashion",
        "brand": "Liliput",
        "price": 1899.0,
        "stock": 35,
        "image_url": "https://images.unsplash.com/photo-1621452773781-0f992fd1f5cb?w=400",
        "description": "Beautiful multi-tiered tulle party dress with satin sash bow and delicate sequin flower embroidery."
    },
    {
        "product_id": 412,
        "product_name": "Gini & Jony Girls' Denim Dungarees",
        "category": "Fashion",
        "brand": "Gini & Jony",
        "price": 2199.0,
        "stock": 50,
        "image_url": "https://images.unsplash.com/photo-1519457431-44cac6cfa89a?w=400",
        "description": "Classic wash stretch denim dungarees for girls with adjustable shoulder straps and side pocket details."
    },
    {
        "product_id": 413,
        "product_name": "H&M Kids Cotton Tees (3-Pack)",
        "category": "Fashion",
        "brand": "H&M Kids",
        "price": 1299.0,
        "stock": 120,
        "image_url": "https://images.unsplash.com/photo-1618220179428-22790b461013?w=400",
        "description": "Pack of 3 colorful soft organic cotton crewneck t-shirts featuring playful cartoon prints."
    },
    {
        "product_id": 414,
        "product_name": "US Polo Assn Kids Hooded Jacket",
        "category": "Fashion",
        "brand": "USPA Kids",
        "price": 2799.0,
        "stock": 30,
        "image_url": "https://images.unsplash.com/photo-1603252109303-2751441dd157?w=400",
        "description": "Comfy quilted hooded winter jacket for girls with fleece lining and zipper side pockets."
    },
    {
        "product_id": 415,
        "product_name": "Mothercare Girls' Summer Romper Set",
        "category": "Fashion",
        "brand": "Mothercare",
        "price": 1599.0,
        "stock": 70,
        "image_url": "https://images.unsplash.com/photo-1503919545889-aef636e10ad4?w=400",
        "description": "Pack of 2 pure cotton summer rompers with snap button closures, perfect for active play."
    },
    {
        "product_id": 416,
        "product_name": "Allen Solly Junior Girls' Checkered Skirt",
        "category": "Fashion",
        "brand": "Allen Solly Kids",
        "price": 1499.0,
        "stock": 60,
        "image_url": "https://images.unsplash.com/photo-1508214751196-bcfd4ca60f91?w=400",
        "description": "Smart checkered A-line pleated skirt featuring comfortable elasticated inner button adjusters."
    },
    {
        "product_id": 417,
        "product_name": "Liliput Girls' Printed Nightwear Suit",
        "category": "Fashion",
        "brand": "Liliput",
        "price": 999.0,
        "stock": 140,
        "image_url": "https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=400",
        "description": "Cozy two-piece night suit in lightweight breathable jersey cotton, decorated with cute star prints."
    },
    {
        "product_id": 418,
        "product_name": "Gini & Jony Girls' Cotton Leggings Set",
        "category": "Fashion",
        "brand": "Gini & Jony",
        "price": 1199.0,
        "stock": 110,
        "image_url": "https://images.unsplash.com/photo-1519238263530-99bdd11df2ea?w=400",
        "description": "Pack of 3 ankle-length stretch cotton leggings, perfect for styling under kurtas or tops."
    },
    {
        "product_id": 419,
        "product_name": "Zara Kids Hooded Sweatshirt",
        "category": "Fashion",
        "brand": "Zara Kids",
        "price": 1990.0,
        "stock": 45,
        "image_url": "https://images.unsplash.com/photo-1611601679655-7c8bc197f0c6?w=400",
        "description": "Cozy drop-shoulder fleece hoodie with a front kangaroo pocket and ribbed wrist cuffs."
    },
    {
        "product_id": 420,
        "product_name": "Crocs Kids Classic Clogs",
        "category": "Fashion",
        "brand": "Crocs",
        "price": 2495.0,
        "stock": 85,
        "image_url": "https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?w=400",
        "description": "Lightweight, waterproof, and slip-resistant classic clogs with breathable ventilation holes."
    }
]

# Insert products
try:
    # Update product counter sequence
    counters_col.update_one({"_id": "product_id"}, {"$max": {"seq": 420}}, upsert=True)
    
    result = products_col.insert_many(apparel_products)
    print(f"[Success] Inserted {len(result.inserted_ids)} premium women's and girls' clothing products.")
except Exception as e:
    print(f"[Error] Failed to insert apparel products: {e}")
