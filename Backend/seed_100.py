"""
seed_100.py - Script to seed 100 premium products into the database.
Connects to MongoDB Atlas using variables loaded from the local .env file.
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

# Clear existing products
products_col.delete_many({})
print("[Success] Cleared existing products collection.")

# Reset product counter to 300
counters_col.update_one({"_id": "product_id"}, {"$set": {"seq": 300}}, upsert=True)

# Define 100 premium products
large_products_list = [
    # ─── ELECTRONICS (25 Products) ────────────────────────────────────────────
    {
        "product_id": 301,
        "product_name": "Samsung Galaxy S25 Ultra",
        "category": "Electronics",
        "brand": "Samsung",
        "price": 124999.0,
        "stock": 50,
        "image_url": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=400",
        "description": "Premium flagship Android smartphone featuring advanced AI, 200MP camera, and built-in S-Pen."
    },
    {
        "product_id": 302,
        "product_name": "MacBook Air M3 15-inch",
        "category": "Electronics",
        "brand": "Apple",
        "price": 134900.0,
        "stock": 25,
        "image_url": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=400",
        "description": "Blazing fast laptop powered by the Apple M3 chip, featuring a thin liquid retina display and silent fanless design."
    },
    {
        "product_id": 303,
        "product_name": "Sony WH-1000XM5 ANC Headphones",
        "category": "Electronics",
        "brand": "Sony",
        "price": 29990.0,
        "stock": 80,
        "image_url": "https://images.unsplash.com/photo-1618366712010-f4ae9c647dcb?w=400",
        "description": "Industry-leading active noise cancelling wireless over-ear headphones with exceptional sound fidelity."
    },
    {
        "product_id": 304,
        "product_name": "iPad Pro M4 11-inch",
        "category": "Electronics",
        "brand": "Apple",
        "price": 99900.0,
        "stock": 40,
        "image_url": "https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=400",
        "description": "Ultra-thin iPad Pro featuring double-stack Tandem OLED display and powerful Apple M4 processor."
    },
    {
        "product_id": 305,
        "product_name": "Dell UltraSharp 27 4K Hub Monitor",
        "category": "Electronics",
        "brand": "Dell",
        "price": 42999.0,
        "stock": 15,
        "image_url": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=400",
        "description": "Professional 27-inch 4K USB-C hub monitor with IPS Black technology, height adjustable stand, and high color accuracy."
    },
    {
        "product_id": 306,
        "product_name": "Keychron Q1 Pro Mechanical Keyboard",
        "category": "Electronics",
        "brand": "Keychron",
        "price": 18499.0,
        "stock": 35,
        "image_url": "https://images.unsplash.com/photo-1618384887929-16ec33faf9c1?w=400",
        "description": "Full-metal QMK/VIA wireless custom mechanical keyboard with hot-swappable switches and double-gasket design."
    },
    {
        "product_id": 307,
        "product_name": "Logitech MX Master 3S Wireless Mouse",
        "category": "Electronics",
        "brand": "Logitech",
        "price": 9495.0,
        "stock": 90,
        "image_url": "https://images.unsplash.com/photo-1615663245857-ac93bb7c39e7?w=400",
        "description": "Ergonomic wireless performance mouse featuring 8K DPI tracking and silent-click switches for creators."
    },
    {
        "product_id": 308,
        "product_name": "Apple Watch Series 10",
        "category": "Electronics",
        "brand": "Apple",
        "price": 46900.0,
        "stock": 60,
        "image_url": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=400",
        "description": "Advanced health tracking smartwatch with a wider and thinner display, ECG sensor, and sleep apnea tracking."
    },
    {
        "product_id": 309,
        "product_name": "Bose SoundLink Revolve+ II Speaker",
        "category": "Electronics",
        "brand": "Bose",
        "price": 24500.0,
        "stock": 45,
        "image_url": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=400",
        "description": "Premium 360-degree portable Bluetooth speaker with deep, loud, and immersive audio performance."
    },
    {
        "product_id": 310,
        "product_name": "Anker 737 Power Bank (PowerCore 24K)",
        "category": "Electronics",
        "brand": "Anker",
        "price": 12999.0,
        "stock": 110,
        "image_url": "https://images.unsplash.com/photo-1609592424109-dd9892f1b17c?w=400",
        "description": "Ultra-high capacity power bank featuring 140W two-way fast charging, smart digital display, and 3 ports."
    },
    {
        "product_id": 311,
        "product_name": "Meta Quest 3 VR Headset (128GB)",
        "category": "Electronics",
        "brand": "Meta",
        "price": 49999.0,
        "stock": 20,
        "image_url": "https://images.unsplash.com/photo-1622979135225-d2ba269cf1ac?w=400",
        "description": "Next-generation mixed reality headset with dual screen displays, spatial audio, and full-color passthrough."
    },
    {
        "product_id": 312,
        "product_name": "GoPro HERO12 Black Action Camera",
        "category": "Electronics",
        "brand": "GoPro",
        "price": 37990.0,
        "stock": 30,
        "image_url": "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=400",
        "description": "Waterproof action camera with high dynamic range (HDR) 5.3K video capabilities and advanced HyperSmooth stabilization."
    },
    {
        "product_id": 313,
        "product_name": "DJI Mini 4 Pro Drone",
        "category": "Electronics",
        "brand": "DJI",
        "price": 85000.0,
        "stock": 12,
        "image_url": "https://images.unsplash.com/photo-1508614589041-895b88991e3e?w=400",
        "description": "Ultra-lightweight mini camera drone featuring omnidirectional obstacle sensing and 4K HDR vertical video."
    },
    {
        "product_id": 314,
        "product_name": "ASUS ROG Zephyrus G14 Gaming Laptop",
        "category": "Electronics",
        "brand": "ASUS",
        "price": 164990.0,
        "stock": 18,
        "image_url": "https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=400",
        "description": "Powerful, portable gaming notebook featuring Ryzen 9 processor, RTX 4060 graphics, and custom OLED display."
    },
    {
        "product_id": 315,
        "product_name": "Nothing Ear (a) ANC Earbuds",
        "category": "Electronics",
        "brand": "Nothing",
        "price": 7999.0,
        "stock": 70,
        "image_url": "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=400",
        "description": "Stylish transparent wireless earbuds with active noise cancellation, deep bass, and compact bubble case design."
    },
    {
        "product_id": 316,
        "product_name": "Elgato Stream Deck MK.2",
        "category": "Electronics",
        "brand": "Elgato",
        "price": 13999.0,
        "stock": 40,
        "image_url": "https://images.unsplash.com/photo-1616440347437-b1c73416efc2?w=400",
        "description": "Studio controller interface featuring 15 customizable LCD keys to control apps, tools, and platforms."
    },
    {
        "product_id": 317,
        "product_name": "WD Black SN850X 2TB NVMe SSD",
        "category": "Electronics",
        "brand": "Western Digital",
        "price": 16500.0,
        "stock": 100,
        "image_url": "https://images.unsplash.com/photo-1591405351990-4726e331f141?w=400",
        "description": "High-speed PCIe Gen4 storage card with read speeds up to 7300MB/s, designed for gaming and editing."
    },
    {
        "product_id": 318,
        "product_name": "Razer DeathAdder V3 Pro Mouse",
        "category": "Electronics",
        "brand": "Razer",
        "price": 14999.0,
        "stock": 55,
        "image_url": "https://images.unsplash.com/photo-1629429408209-1f912961dbd8?w=400",
        "description": "Ultra-lightweight wireless esports gaming mouse with ergonomic shape and Razer Focus Pro 30K Optical Sensor."
    },
    {
        "product_id": 319,
        "product_name": "Nintendo Switch OLED Model",
        "category": "Electronics",
        "brand": "Nintendo",
        "price": 31999.0,
        "stock": 50,
        "image_url": "https://images.unsplash.com/photo-1578632767115-351597cf2477?w=400",
        "description": "Portable hybrid gaming system featuring a vibrant 7-inch OLED screen, wide adjustable stand, and wired LAN dock."
    },
    {
        "product_id": 320,
        "product_name": "Sony Alpha 7 IV Mirrorless Camera",
        "category": "Electronics",
        "brand": "Sony",
        "price": 218990.0,
        "stock": 10,
        "image_url": "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=400",
        "description": "Professional mirrorless photo camera with 33MP Exmor R sensor, hybrid autofocus, and 4K 60p video capabilities."
    },
    {
        "product_id": 321,
        "product_name": "Kindle Paperwhite (16GB)",
        "category": "Electronics",
        "brand": "Amazon",
        "price": 14999.0,
        "stock": 90,
        "image_url": "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=400",
        "description": "Waterproof e-reader with 6.8-inch display, adjustable warm light, and up to 10 weeks of battery life."
    },
    {
        "product_id": 322,
        "product_name": "Audio-Technica AT2020USB+ Mic",
        "category": "Electronics",
        "brand": "Audio-Technica",
        "price": 12900.0,
        "stock": 42,
        "image_url": "https://images.unsplash.com/photo-1590602847861-f357a9332bbc?w=400",
        "description": "Cardioid condenser USB studio microphone with headphone output and mix volume control for creators."
    },
    {
        "product_id": 323,
        "product_name": "Sennheiser HD 560S Headphones",
        "category": "Electronics",
        "brand": "Sennheiser",
        "price": 17990.0,
        "stock": 30,
        "image_url": "https://images.unsplash.com/photo-1613040809024-b4ef7ba99bc3?w=400",
        "description": "Open-back reference headphones designed for mixing, editing, and critical listening with clear detail response."
    },
    {
        "product_id": 324,
        "product_name": "SteelSeries Apex Pro TKL Keyboard",
        "category": "Electronics",
        "brand": "SteelSeries",
        "price": 19999.0,
        "stock": 25,
        "image_url": "https://images.unsplash.com/photo-1595225476474-87563907a212?w=400",
        "description": "Mechanical gaming keyboard with adjustable OmniPoint switches, OLED display screen, and magnetic wrist rest."
    },
    {
        "product_id": 325,
        "product_name": "TP-Link Deco XE75 Mesh Wi-Fi 6E",
        "category": "Electronics",
        "brand": "TP-Link",
        "price": 27999.0,
        "stock": 30,
        "image_url": "https://images.unsplash.com/photo-1544197150-b99a580bb7a8?w=400",
        "description": "Whole-home mesh system providing high-speed Wi-Fi 6E coverage up to 5500 sq.ft., eliminating dead zones."
    },

    # ─── FASHION (25 Products) ────────────────────────────────────────────────
    {
        "product_id": 326,
        "product_name": "Nike Air Max 270 Sneakers",
        "category": "Fashion",
        "brand": "Nike",
        "price": 12995.0,
        "stock": 65,
        "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400",
        "description": "Nike's lifestyle silhouette featuring standard-setting comfort and a large Air heel cushion bag."
    },
    {
        "product_id": 327,
        "product_name": "Levi's 501 Original Fit Jeans",
        "category": "Fashion",
        "brand": "Levi's",
        "price": 3999.0,
        "stock": 120,
        "image_url": "https://images.unsplash.com/photo-1542272604-787c3835535d?w=400",
        "description": "Classic straight-leg denim jeans with signature button fly, crafted from durable cotton denim."
    },
    {
        "product_id": 328,
        "product_name": "Adidas Ultraboost Light Shoes",
        "category": "Fashion",
        "brand": "Adidas",
        "price": 18999.0,
        "stock": 50,
        "image_url": "https://images.unsplash.com/photo-1587563871167-1ee9c271a0ef?w=400",
        "description": "Premium lightweight running and walking shoes featuring Boost energy return and Primeknit mesh upper."
    },
    {
        "product_id": 329,
        "product_name": "Tommy Hilfiger Classic Polo T-Shirt",
        "category": "Fashion",
        "brand": "Tommy Hilfiger",
        "price": 2999.0,
        "stock": 140,
        "image_url": "https://images.unsplash.com/photo-1581655353564-df123a1eb820?w=400",
        "description": "Timeless custom-fit polo shirt crafted from breathable cotton pique fabric, with embroidered brand flag."
    },
    {
        "product_id": 330,
        "product_name": "Ray-Ban Classic Wayfarer Sunglasses",
        "category": "Fashion",
        "brand": "Ray-Ban",
        "price": 9990.0,
        "stock": 75,
        "image_url": "https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=400",
        "description": "Iconic Wayfarer style sunglasses featuring durable acetate frame and crystal green UV protection lenses."
    },
    {
        "product_id": 331,
        "product_name": "Casio G-Shock GA-2100 Black",
        "category": "Fashion",
        "brand": "Casio",
        "price": 7995.0,
        "stock": 110,
        "image_url": "https://images.unsplash.com/photo-1522312346375-d1a52e2b99b3?w=400",
        "description": "Sleek carbon core guard octagonal structure watch, shockproof and water-resistant up to 200 meters."
    },
    {
        "product_id": 332,
        "product_name": "Zara Over-Sized Denim Jacket",
        "category": "Fashion",
        "brand": "Zara",
        "price": 4990.0,
        "stock": 45,
        "image_url": "https://images.unsplash.com/photo-1576995853123-5a10305d93c0?w=400",
        "description": "Comfortable washed oversized denim jacket with classic collar and front metal button closure."
    },
    {
        "product_id": 333,
        "product_name": "Puma Classic Suede Sneakers",
        "category": "Fashion",
        "brand": "Puma",
        "price": 6999.0,
        "stock": 80,
        "image_url": "https://images.unsplash.com/photo-1606107557195-0e29a4b5b4aa?w=400",
        "description": "Retro low-rise casual sneakers in soft genuine suede, with rubber midsole and lace closure."
    },
    {
        "product_id": 334,
        "product_name": "Fossil Minimalist Leather Watch",
        "category": "Fashion",
        "brand": "Fossil",
        "price": 11995.0,
        "stock": 60,
        "image_url": "https://images.unsplash.com/photo-1614162692292-7ac56d7f7f1e?w=400",
        "description": "Slim, elegant watch featuring gray sunray dial, brown genuine leather strap, and Japanese quartz movement."
    },
    {
        "product_id": 335,
        "product_name": "Herschel Heritage Backpack",
        "category": "Fashion",
        "brand": "Herschel",
        "price": 5499.0,
        "stock": 90,
        "image_url": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400",
        "description": "Classic functional daypack with signature striped liner, padded laptop sleeve, and front storage pocket."
    },
    {
        "product_id": 336,
        "product_name": "Wildhorn Genuine Leather Wallet",
        "category": "Fashion",
        "brand": "Wildhorn",
        "price": 999.0,
        "stock": 300,
        "image_url": "https://images.unsplash.com/photo-1627123424574-724758594e93?w=400",
        "description": "Handcrafted textured leather bi-fold wallet for men with integrated card slots and currency compartments."
    },
    {
        "product_id": 337,
        "product_name": "Nike Club Fleece Hoodie",
        "category": "Fashion",
        "brand": "Nike",
        "price": 3495.0,
        "stock": 130,
        "image_url": "https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=400",
        "description": "Cozy brushed-back fleece pullover hoodie with drawstring hood and embroidered swoosh logo."
    },
    {
        "product_id": 338,
        "product_name": "Superdry Vintage Logo Tee",
        "category": "Fashion",
        "brand": "Superdry",
        "price": 1999.0,
        "stock": 150,
        "image_url": "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=400",
        "description": "Classic crew neck organic cotton t-shirt with signature puff print puff Superdry logo."
    },
    {
        "product_id": 339,
        "product_name": "United Colors of Benetton Chinos",
        "category": "Fashion",
        "brand": "UCB",
        "price": 2799.0,
        "stock": 85,
        "image_url": "https://images.unsplash.com/photo-1479064555552-3ef4979f8908?w=400",
        "description": "Smart-casual slim fit stretch cotton chino trousers with side and welt button back pockets."
    },
    {
        "product_id": 340,
        "product_name": "Clarks Desert Boot in Suede",
        "category": "Fashion",
        "brand": "Clarks",
        "price": 10999.0,
        "stock": 35,
        "image_url": "https://images.unsplash.com/photo-1520639888713-7851133b1ed0?w=400",
        "description": "Iconic ankle boots featuring premium sand suede upper, clean double eyelet design, and signature crepe sole."
    },
    {
        "product_id": 341,
        "product_name": "H&M Wool Blend Trench Coat",
        "category": "Fashion",
        "brand": "H&M",
        "price": 6999.0,
        "stock": 25,
        "image_url": "https://images.unsplash.com/photo-1539571696357-5a69c17a67c6?w=400",
        "description": "Double-breasted knee-length trench coat in a warm wool blend, with notch lapels and removable tie belt."
    },
    {
        "product_id": 342,
        "product_name": "Vans Old Skool Classic Skate Shoes",
        "category": "Fashion",
        "brand": "Vans",
        "price": 4999.0,
        "stock": 140,
        "image_url": "https://images.unsplash.com/photo-1525966222134-fcfa99b8ae77?w=400",
        "description": "Iconic low-top canvas and suede shoes with side stripe design and signature waffle outsoles."
    },
    {
        "product_id": 343,
        "product_name": "Allen Solly Slim Fit Blazer",
        "category": "Fashion",
        "brand": "Allen Solly",
        "price": 5999.0,
        "stock": 40,
        "image_url": "https://images.unsplash.com/photo-1593030103066-0093718efeb9?w=400",
        "description": "Single-breasted formal blazer in a lightweight viscose blend, styled with lapel collar and flap pockets."
    },
    {
        "product_id": 344,
        "product_name": "Under Armour Sports Training Cap",
        "category": "Fashion",
        "brand": "Under Armour",
        "price": 1499.0,
        "stock": 120,
        "image_url": "https://images.unsplash.com/photo-1588850561407-ed78c282e89b?w=400",
        "description": "Classic curved brim baseball cap with sweat-wicking band and pre-curved visor."
    },
    {
        "product_id": 345,
        "product_name": "Daniel Wellington Classic Watch",
        "category": "Fashion",
        "brand": "Daniel Wellington",
        "price": 14499.0,
        "stock": 50,
        "image_url": "https://images.unsplash.com/photo-1524805444758-089113d48a6d?w=400",
        "description": "Ultra-thin analog dress watch with eggshell white dial, gold finish, and interchangeable NATO strap."
    },
    {
        "product_id": 346,
        "product_name": "ASICS Gel-Kayano 30 Running Shoes",
        "category": "Fashion",
        "brand": "ASICS",
        "price": 15999.0,
        "stock": 45,
        "image_url": "https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?w=400",
        "description": "Premium structured stability running shoes with advanced FF Blast+ cushioning for high comfort."
    },
    {
        "product_id": 347,
        "product_name": "Jack & Jones Slim Fit Henley Tee",
        "category": "Fashion",
        "brand": "Jack & Jones",
        "price": 1299.0,
        "stock": 160,
        "image_url": "https://images.unsplash.com/photo-1620799140408-edc6dcb6d633?w=400",
        "description": "Casual waffle knit henley shirt with three-button placket, soft textured cotton fabric."
    },
    {
        "product_id": 348,
        "product_name": "Calvin Klein Leather Belt",
        "category": "Fashion",
        "brand": "Calvin Klein",
        "price": 3499.0,
        "stock": 95,
        "image_url": "https://images.unsplash.com/photo-1624222247344-550fb8ecf782?w=400",
        "description": "Classic formal dress belt crafted from smooth black genuine leather, featuring brushed steel buckle."
    },
    {
        "product_id": 349,
        "product_name": "Bata Premium Formal Derby Shoes",
        "category": "Fashion",
        "brand": "Bata",
        "price": 2499.0,
        "stock": 110,
        "image_url": "https://images.unsplash.com/photo-1486308512493-ae6a6e4d3db2?w=400",
        "description": "Polished lace-up leather derby shoes, standard comfort footbed, ideal for business and formal settings."
    },
    {
        "product_id": 350,
        "product_name": "Nike Performance Crew Socks (3-Pack)",
        "category": "Fashion",
        "brand": "Nike",
        "price": 995.0,
        "stock": 250,
        "image_url": "https://images.unsplash.com/photo-1607345366928-199ea26cfe3e?w=400",
        "description": "Premium athletic cushion crew socks with sweat-wicking fiber bands to keep feet dry and comfortable."
    },

    # ─── HOME & KITCHEN (20 Products) ─────────────────────────────────────────
    {
        "product_id": 351,
        "product_name": "Philips Air Fryer XL (4.1L)",
        "category": "Home & Kitchen",
        "brand": "Philips",
        "price": 8999.0,
        "stock": 55,
        "image_url": "https://images.unsplash.com/photo-1621972750749-0fbb1abb7736?w=400",
        "description": "Heathy air fryer with rapid air technology to fry, bake, grill, and roast with up to 90% less fat."
    },
    {
        "product_id": 352,
        "product_name": "Nespresso Vertuo Next Coffee Maker",
        "category": "Home & Kitchen",
        "brand": "Nespresso",
        "price": 19999.0,
        "stock": 30,
        "image_url": "https://images.unsplash.com/photo-1517256064527-09c53b2d0bc6?w=400",
        "description": "Smart automatic coffee maker utilizing barcode reading capsules for bespoke crema espresso cups."
    },
    {
        "product_id": 353,
        "product_name": "Dyson V15 Detect Vacuum Cleaner",
        "category": "Home & Kitchen",
        "brand": "Dyson",
        "price": 62900.0,
        "stock": 15,
        "image_url": "https://images.unsplash.com/photo-1558618666-fcd25c85f82e?w=400",
        "description": "Cordless vacuum cleaner with custom laser dust illumination, piezo sensor acoustic analysis, and high suction."
    },
    {
        "product_id": 354,
        "product_name": "Prestige Iris 750W Mixer Grinder",
        "category": "Home & Kitchen",
        "brand": "Prestige",
        "price": 3499.0,
        "stock": 120,
        "image_url": "https://images.unsplash.com/photo-1578643463396-0997cb5328c1?w=400",
        "description": "Heavy-duty mixer grinder with 750-watt motor, 3 stainless steel jars, and a transparent juicer jar."
    },
    {
        "product_id": 355,
        "product_name": "Kent Ultra Storage Water Purifier",
        "category": "Home & Kitchen",
        "brand": "Kent",
        "price": 8500.0,
        "stock": 40,
        "image_url": "https://images.unsplash.com/photo-1585832770485-e68a5dbfad52?w=400",
        "description": "Wall-mountable UV+UF double purification water filter with an 8-liter storage tank."
    },
    {
        "product_id": 356,
        "product_name": "Wonderchef Nutri-Blend Blender (22K RPM)",
        "category": "Home & Kitchen",
        "brand": "Wonderchef",
        "price": 2999.0,
        "stock": 180,
        "image_url": "https://images.unsplash.com/photo-1570222019484-c8e07973fc75?w=400",
        "description": "Compact super-fast bullet blender for making smoothies, grinding spices, and extracting nutrients."
    },
    {
        "product_id": 357,
        "product_name": "Solimo Memory Foam Pillow Set (Pack of 2)",
        "category": "Home & Kitchen",
        "brand": "Solimo",
        "price": 1499.0,
        "stock": 200,
        "image_url": "https://images.unsplash.com/photo-1631679706909-1844bbd07221?w=400",
        "description": "Pressure-relieving contour memory foam pillows for spinal support and restful sleep."
    },
    {
        "product_id": 358,
        "product_name": "Borosil Professional Chef Knife Set",
        "category": "Home & Kitchen",
        "brand": "Borosil",
        "price": 1999.0,
        "stock": 90,
        "image_url": "https://images.unsplash.com/photo-1593113630400-ea4288922497?w=400",
        "description": "Premium kitchen cutlery set with high-carbon stainless steel blades and ergonomic non-slip handles."
    },
    {
        "product_id": 359,
        "product_name": "Morphy Richards 24L Oven Toaster Grill",
        "category": "Home & Kitchen",
        "brand": "Morphy Richards",
        "price": 7499.0,
        "stock": 35,
        "image_url": "https://images.unsplash.com/photo-1584269600464-37b1b58a9fe7?w=400",
        "description": "Versatile OTG with 24-liter capacity, motorized rotisserie, and adjustable timer for baking and grilling."
    },
    {
        "product_id": 360,
        "product_name": "Pigeon Amaze Stainless Steel Kettle",
        "category": "Home & Kitchen",
        "brand": "Pigeon",
        "price": 799.0,
        "stock": 250,
        "image_url": "https://images.unsplash.com/photo-1576092768241-dec231879fc3?w=400",
        "description": "Rapid boiling 1500W electric kettle with 1.5-liter capacity and automatic shut-off safety sensor."
    },
    {
        "product_id": 361,
        "product_name": "Xiaomi Smart Air Purifier 4",
        "category": "Home & Kitchen",
        "brand": "Xiaomi",
        "price": 14999.0,
        "stock": 48,
        "image_url": "https://images.unsplash.com/photo-1585338107529-13afc5f02586?w=400",
        "description": "Smart air filter with three-stage filtration, true HEPA layer, and smart app scheduling to clear smoke."
    },
    {
        "product_id": 362,
        "product_name": "Wipro Smart LED Table Lamp",
        "category": "Home & Kitchen",
        "brand": "Wipro",
        "price": 1999.0,
        "stock": 110,
        "image_url": "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=400",
        "description": "Adjustable reading table lamp with built-in Wi-Fi, customizable color temperatures, and smart home support."
    },
    {
        "product_id": 363,
        "product_name": "Cello Opalware Divine Dinner Set (30-Piece)",
        "category": "Home & Kitchen",
        "brand": "Cello",
        "price": 3299.0,
        "stock": 70,
        "image_url": "https://images.unsplash.com/photo-1610701596007-11502861dcfa?w=400",
        "description": "Elegant opalware dinnerware set, chip-resistant, microwave safe, and easy to clean."
    },
    {
        "product_id": 364,
        "product_name": "Milton Thermosteel Flip Lid Bottle (1L)",
        "category": "Home & Kitchen",
        "brand": "Milton",
        "price": 999.0,
        "stock": 300,
        "image_url": "https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=400",
        "description": "Vacuum-insulated double walled stainless steel bottle that keeps beverages hot or cold for 24 hours."
    },
    {
        "product_id": 365,
        "product_name": "Black + Decker Compact Steam Iron",
        "category": "Home & Kitchen",
        "brand": "Black + Decker",
        "price": 1799.0,
        "stock": 130,
        "image_url": "https://images.unsplash.com/photo-1495555961987-6d4c1ecb7be3?w=400",
        "description": "Non-stick soleplate steam iron with temperature dial control and anti-drip system."
    },
    {
        "product_id": 366,
        "product_name": "Sleepyhead Reversible Comforter",
        "category": "Home & Kitchen",
        "brand": "Sleepyhead",
        "price": 2199.0,
        "stock": 85,
        "image_url": "https://images.unsplash.com/photo-1522771739844-6a9f6d5f14af?w=400",
        "description": "All-season microfibre reversible comforter, hypoallergenic, soft and lightweight."
    },
    {
        "product_id": 367,
        "product_name": "Cuisinart 2-Slice Metal Classic Toaster",
        "category": "Home & Kitchen",
        "brand": "Cuisinart",
        "price": 4999.0,
        "stock": 50,
        "image_url": "https://images.unsplash.com/photo-1585238342024-78d387f4a707?w=400",
        "description": "Compact toaster in brushed stainless steel with custom browning dials, defrost, and bagel functions."
    },
    {
        "product_id": 368,
        "product_name": "Prestige Induction Cooktop (1900W)",
        "category": "Home & Kitchen",
        "brand": "Prestige",
        "price": 2799.0,
        "stock": 75,
        "image_url": "https://images.unsplash.com/photo-1556910103-1c02745aae4d?w=400",
        "description": "Compact electromagnetic induction cooker with pre-programmed Indian cooking menus and child safety lock."
    },
    {
        "product_id": 369,
        "product_name": "Lock & Lock Airtight Container Set (6-Piece)",
        "category": "Home & Kitchen",
        "brand": "Lock & Lock",
        "price": 1499.0,
        "stock": 140,
        "image_url": "https://images.unsplash.com/photo-1606787366850-de6330128bfc?w=400",
        "description": "Leak-proof BPA-free food storage containers with four-side locking system, safe for microwave and freezer."
    },
    {
        "product_id": 370,
        "product_name": "Kross Clean Spin Mop & Bucket",
        "category": "Home & Kitchen",
        "brand": "Kross",
        "price": 1299.0,
        "stock": 160,
        "image_url": "https://images.unsplash.com/photo-1581578731548-c64695cc6952?w=400",
        "description": "Efficient spin cleaning mop kit with microfibre head, steel wringer, and dual spout bucket."
    },

    # ─── BOOKS (15 Products) ──────────────────────────────────────────────────
    {
        "product_id": 371,
        "product_name": "Atomic Habits by James Clear",
        "category": "Books",
        "brand": "Penguin Business",
        "price": 499.0,
        "stock": 500,
        "image_url": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400",
        "description": "An easy and proven way to build good habits and break bad ones, packed with practical instructions."
    },
    {
        "product_id": 372,
        "product_name": "The Psychology of Money by Morgan Housel",
        "category": "Books",
        "brand": "Jaico Publishing",
        "price": 350.0,
        "stock": 450,
        "image_url": "https://images.unsplash.com/photo-1592492159418-06f3ad99b02a?w=400",
        "description": "Timeless lessons on wealth, greed, and happiness, exploring the soft skills of personal finance."
    },
    {
        "product_id": 373,
        "product_name": "Sapiens: A Brief History of Humankind",
        "category": "Books",
        "brand": "Harvill Secker",
        "price": 599.0,
        "stock": 380,
        "image_url": "https://images.unsplash.com/photo-1589829085413-56de8ae18c73?w=400",
        "description": "Yuval Noah Harari's ground-breaking exploration of how Homo Sapiens came to dominate the Earth."
    },
    {
        "product_id": 374,
        "product_name": "Deep Work by Cal Newport",
        "category": "Books",
        "brand": "Grand Central",
        "price": 399.0,
        "stock": 250,
        "image_url": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400",
        "description": "Rules for focused success in a distracted world, showcasing how to cultivate intense cognitive focus."
    },
    {
        "product_id": 375,
        "product_name": "Can't Hurt Me by David Goggins",
        "category": "Books",
        "brand": "Lioncrest",
        "price": 699.0,
        "stock": 300,
        "image_url": "https://images.unsplash.com/photo-1506880018603-83d5b814b5a6?w=400",
        "description": "Master Your Mind and Defy the Odds — the autobiography of David Goggins, the world's toughest man."
    },
    {
        "product_id": 376,
        "product_name": "Zero to One by Peter Thiel",
        "category": "Books",
        "brand": "Crown Business",
        "price": 450.0,
        "stock": 200,
        "image_url": "https://images.unsplash.com/photo-1618666012174-83b441c0bc76?w=400",
        "description": "Notes on startups, or how to build the future, exploring new ways of thinking about innovation."
    },
    {
        "product_id": 377,
        "product_name": "Thinking, Fast and Slow",
        "category": "Books",
        "brand": "Farrar, Straus",
        "price": 525.0,
        "stock": 180,
        "image_url": "https://images.unsplash.com/photo-1541963463532-d68292c34b19?w=400",
        "description": "Daniel Kahneman's deep dive into the two systems that drive the way we think — fast and slow."
    },
    {
        "product_id": 378,
        "product_name": "The Alchemist by Paulo Coelho",
        "category": "Books",
        "brand": "HarperOne",
        "price": 299.0,
        "stock": 400,
        "image_url": "https://images.unsplash.com/photo-1497633762265-9d179a990aa6?w=400",
        "description": "A beautiful fable about following your dreams, tracking the journey of Santiago, an Andalusian shepherd."
    },
    {
        "product_id": 379,
        "product_name": "Dune by Frank Herbert",
        "category": "Books",
        "brand": "Ace Books",
        "price": 699.0,
        "stock": 150,
        "image_url": "https://images.unsplash.com/photo-1531988042231-d39a9cc12a9a?w=400",
        "description": "The masterpiece of science fiction setting Paul Atreides on his epic path on the desert planet Arrakis."
    },
    {
        "product_id": 380,
        "product_name": "Educated by Tara Westover",
        "category": "Books",
        "brand": "Random House",
        "price": 499.0,
        "stock": 220,
        "image_url": "https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?w=400",
        "description": "A heart-wrenching memoir of a girl who leaves her survivalist family in Idaho to pursue higher education."
    },
    {
        "product_id": 381,
        "product_name": "The Lean Startup by Eric Ries",
        "category": "Books",
        "brand": "Crown Business",
        "price": 550.0,
        "stock": 170,
        "image_url": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400",
        "description": "How today's entrepreneurs use continuous innovation to create radically successful businesses."
    },
    {
        "product_id": 382,
        "product_name": "Project Hail Mary by Andy Weir",
        "category": "Books",
        "brand": "Ballantine Books",
        "price": 599.0,
        "stock": 160,
        "image_url": "https://images.unsplash.com/photo-1610116306796-6ebd7a489c9d?w=400",
        "description": "A lone astronaut must save Earth from an extinction-level threat in this gripping sci-fi adventure."
    },
    {
        "product_id": 383,
        "product_name": "Show Dog by Phil Knight",
        "category": "Books",
        "brand": "Simon & Schuster",
        "price": 499.0,
        "stock": 210,
        "image_url": "https://images.unsplash.com/photo-1535905223009-4a99d2550f28?w=400",
        "description": "A memoir by the creator of Nike, detailing the startup struggles and ultimate success of the brand."
    },
    {
        "product_id": 384,
        "product_name": "Good to Great by Jim Collins",
        "category": "Books",
        "brand": "HarperBusiness",
        "price": 650.0,
        "stock": 190,
        "image_url": "https://images.unsplash.com/photo-1589829085413-56de8ae18c73?w=400",
        "description": "Why some companies make the leap... and others don't, outlining fundamental business management rules."
    },
    {
        "product_id": 385,
        "product_name": "1984 by George Orwell",
        "category": "Books",
        "brand": "Signet Classic",
        "price": 250.0,
        "stock": 350,
        "image_url": "https://images.unsplash.com/photo-1543002588-bfa74002ed7e?w=400",
        "description": "The classic dystopian novel exploring surveillance, totalitarianism, and the loss of individual liberty."
    },

    # ─── SPORTS (15 Products) ─────────────────────────────────────────────────
    {
        "product_id": 386,
        "product_name": "Premium PVC Dumbbells Set (10kg)",
        "category": "Sports",
        "brand": "Lifelong",
        "price": 1499.0,
        "stock": 80,
        "image_url": "https://images.unsplash.com/photo-1638536532686-d610adfc8e5c?w=400",
        "description": "Durable pair of 5kg hexagonal PVC dumbbells, ideal for home fitness strength training."
    },
    {
        "product_id": 387,
        "product_name": "Anti-Slip Premium Yoga Mat (6mm)",
        "category": "Sports",
        "brand": "Lifelong",
        "price": 1299.0,
        "stock": 150,
        "image_url": "https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=400",
        "description": "Eco-friendly premium TPE yoga mat with dual texture anti-skid layers and carrying strap."
    },
    {
        "product_id": 388,
        "product_name": "Nivia Storm Football (Size 5)",
        "category": "Sports",
        "brand": "Nivia",
        "price": 699.0,
        "stock": 160,
        "image_url": "https://images.unsplash.com/photo-1508098682722-e99c43a406b2?w=400",
        "description": "Rubberized football with 32 panels, excellent flight stability, designed for grass training."
    },
    {
        "product_id": 389,
        "product_name": "Decathlon Fitness Gym Bag (30L)",
        "category": "Sports",
        "brand": "Kipsta",
        "price": 999.0,
        "stock": 110,
        "image_url": "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=400",
        "description": "Multi-compartment gym duffel bag with separated waterproof compartment for sneakers."
    },
    {
        "product_id": 390,
        "product_name": "Speedo Elite Swimming Goggles",
        "category": "Sports",
        "brand": "Speedo",
        "price": 1799.0,
        "stock": 70,
        "image_url": "https://images.unsplash.com/photo-1518152006812-edab29b069ac?w=400",
        "description": "Anti-fog wide-vision swimming goggles with soft silicone gaskets and adjustable double strap."
    },
    {
        "product_id": 391,
        "product_name": "Spalding NBA Street Basketball",
        "category": "Sports",
        "brand": "Spalding",
        "price": 1999.0,
        "stock": 65,
        "image_url": "https://images.unsplash.com/photo-1519766304817-4f37bda74a27?w=400",
        "description": "Durable outdoor basketball with deep channel design, designed for concrete street courts."
    },
    {
        "product_id": 392,
        "product_name": "Yonex Nanoray Light Badminton Racket",
        "category": "Sports",
        "brand": "Yonex",
        "price": 2499.0,
        "stock": 50,
        "image_url": "https://images.unsplash.com/photo-1626224583764-f87db24ac4ea?w=400",
        "description": "Ultra-light graphite badminton racket with built-in T-joint for rapid control and high swings."
    },
    {
        "product_id": 393,
        "product_name": "TriggerPoint GRID Foam Roller",
        "category": "Sports",
        "brand": "TriggerPoint",
        "price": 2999.0,
        "stock": 90,
        "image_url": "https://images.unsplash.com/photo-1600881333168-2ef49b341f30?w=400",
        "description": "Multi-density hollow core foam roller for muscle massage, rehab, and physical therapy."
    },
    {
        "product_id": 394,
        "product_name": "Fitbit Charge 6 Fitness Tracker",
        "category": "Sports",
        "brand": "Fitbit",
        "price": 14999.0,
        "stock": 40,
        "image_url": "https://images.unsplash.com/photo-1557935728-e6d1eaabe558?w=400",
        "description": "Sports band featuring built-in GPS, active zone minutes, heart rate monitor, and stress tracking."
    },
    {
        "product_id": 395,
        "product_name": "Coleman Sundome 2-Person Camping Tent",
        "category": "Sports",
        "brand": "Coleman",
        "price": 5499.0,
        "stock": 25,
        "image_url": "https://images.unsplash.com/photo-1504280390367-361c6d9f38f4?w=400",
        "description": "Easy setup dome tent featuring WeatherTec system to keep you dry, ideal for outdoor camping."
    },
    {
        "product_id": 396,
        "product_name": "Lifestraw Personal Water Filter",
        "category": "Sports",
        "brand": "LifeStraw",
        "price": 1999.0,
        "stock": 130,
        "image_url": "https://images.unsplash.com/photo-1544197150-b99a580bb7a8?w=400",
        "description": "Emergency microfiltration straw removing 99.9999% of bacteria and parasites from outdoor water."
    },
    {
        "product_id": 397,
        "product_name": "Wilson US Open Tennis Balls (4-Can)",
        "category": "Sports",
        "brand": "Wilson",
        "price": 799.0,
        "stock": 180,
        "image_url": "https://images.unsplash.com/photo-1599447421416-3414500d18a5?w=400",
        "description": "Premium extra duty felt tennis balls, official ball of the US Open, designed for hard courts."
    },
    {
        "product_id": 398,
        "product_name": "Resistance Bands Exercise Set",
        "category": "Sports",
        "brand": "Lifelong",
        "price": 899.0,
        "stock": 220,
        "image_url": "https://images.unsplash.com/photo-1517838277536-f5f99be501cd?w=400",
        "description": "Set of 5 stackable resistance tubes with foam handles, ankle straps, door anchor, and carry case."
    },
    {
        "product_id": 399,
        "product_name": "Segway Ninebot KickScooter F25",
        "category": "Sports",
        "brand": "Segway",
        "price": 38999.0,
        "stock": 15,
        "image_url": "https://images.unsplash.com/photo-1608613304899-ea8098577e38?w=400",
        "description": "Electric folding kick scooter with 10-inch pneumatic tires, smart app connectivity, and 25km range."
    },
    {
        "product_id": 400,
        "product_name": "Everlast Elite Pro Boxing Gloves (14oz)",
        "category": "Sports",
        "brand": "Everlast",
        "price": 3499.0,
        "stock": 35,
        "image_url": "https://images.unsplash.com/photo-1549719386-74dfcbf7dbed?w=400",
        "description": "Synthetic leather training boxing gloves with hook-and-loop wrist straps, ideal for bag work."
    }
]

# Write to Database
try:
    result = products_col.insert_many(large_products_list)
    print(f"[Success] Successfully inserted {len(result.inserted_ids)} premium products.")
except Exception as e:
    print(f"[Error] Failed to insert products: {e}")
