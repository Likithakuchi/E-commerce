"""
views.py - Function-Based Views for E-Commerce REST APIs
All 20 CRUD APIs + utility endpoints using Django JsonResponse
"""

import json
from datetime import datetime, date
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from db import (
    customers_col, categories_col, products_col,
    cart_col, orders_col, get_next_id, seed_data
)


# ─── Helpers ──────────────────────────────────────────────────────────────────

def parse_body(request):
    """Parse JSON body from request."""
    try:
        return json.loads(request.body)
    except (json.JSONDecodeError, Exception):
        return None


def clean_doc(doc):
    """Remove MongoDB _id from document for JSON serialization."""
    if doc and "_id" in doc:
        del doc["_id"]
    return doc


def clean_docs(cursor):
    """Remove MongoDB _id from a list of documents."""
    return [clean_doc(doc) for doc in cursor]


# ═══════════════════════════════════════════════════════════════════════════════
# MODULE 1 — CUSTOMER MANAGEMENT
# ═══════════════════════════════════════════════════════════════════════════════

@csrf_exempt
def add_customer(request):
    """POST /customers/add/ — Register a new customer."""
    if request.method != "POST":
        return JsonResponse({"error": "POST method required"}, status=405)

    data = parse_body(request)
    if not data:
        return JsonResponse({"error": "Invalid JSON body"}, status=400)

    # Check if email already exists
    if customers_col.find_one({"email": data.get("email")}):
        return JsonResponse({"error": "Email already registered"}, status=400)

    customer = {
        "customer_id": get_next_id("customer_id"),
        "full_name": data.get("full_name", ""),
        "email": data.get("email", ""),
        "phone": data.get("phone", ""),
        "address": data.get("address", ""),
        "password": data.get("password", ""),
    }
    customers_col.insert_one(customer)
    return JsonResponse({"message": "Customer registered successfully", "customer": clean_doc(customer)}, status=201)


@csrf_exempt
def get_customers(request):
    """GET /customers/ — Retrieve all customers."""
    if request.method != "GET":
        return JsonResponse({"error": "GET method required"}, status=405)

    customers = clean_docs(customers_col.find())
    # Remove passwords from response
    for c in customers:
        c.pop("password", None)
    return JsonResponse({"customers": customers}, status=200)


@csrf_exempt
def update_customer(request, id):
    """PUT /customers/update/<id>/ — Update customer by customer_id."""
    if request.method != "PUT":
        return JsonResponse({"error": "PUT method required"}, status=405)

    data = parse_body(request)
    if not data:
        return JsonResponse({"error": "Invalid JSON body"}, status=400)

    result = customers_col.update_one(
        {"customer_id": int(id)},
        {"$set": {
            "full_name": data.get("full_name"),
            "email": data.get("email"),
            "phone": data.get("phone"),
            "address": data.get("address"),
        }}
    )
    if result.matched_count == 0:
        return JsonResponse({"error": "Customer not found"}, status=404)
    return JsonResponse({"message": "Customer updated successfully"}, status=200)


@csrf_exempt
def delete_customer(request, id):
    """DELETE /customers/delete/<id>/ — Delete customer by customer_id."""
    if request.method != "DELETE":
        return JsonResponse({"error": "DELETE method required"}, status=405)

    result = customers_col.delete_one({"customer_id": int(id)})
    if result.deleted_count == 0:
        return JsonResponse({"error": "Customer not found"}, status=404)
    return JsonResponse({"message": "Customer deleted successfully"}, status=200)


@csrf_exempt
def login_customer(request):
    """POST /customers/login/ — Authenticate customer."""
    if request.method != "POST":
        return JsonResponse({"error": "POST method required"}, status=405)

    data = parse_body(request)
    if not data:
        return JsonResponse({"error": "Invalid JSON body"}, status=400)

    customer = customers_col.find_one({
        "email": data.get("email"),
        "password": data.get("password")
    })
    if not customer:
        return JsonResponse({"error": "Invalid email or password"}, status=401)

    clean_doc(customer)
    customer.pop("password", None)
    return JsonResponse({"message": "Login successful", "customer": customer}, status=200)


# ═══════════════════════════════════════════════════════════════════════════════
# MODULE 2 — CATEGORY MANAGEMENT
# ═══════════════════════════════════════════════════════════════════════════════

@csrf_exempt
def add_category(request):
    """POST /categories/add/ — Create a new category."""
    if request.method != "POST":
        return JsonResponse({"error": "POST method required"}, status=405)

    data = parse_body(request)
    if not data:
        return JsonResponse({"error": "Invalid JSON body"}, status=400)

    category = {
        "category_id": get_next_id("category_id"),
        "category_name": data.get("category_name", ""),
        "description": data.get("description", ""),
    }
    categories_col.insert_one(category)
    return JsonResponse({"message": "Category added successfully", "category": clean_doc(category)}, status=201)


@csrf_exempt
def get_categories(request):
    """GET /categories/ — Retrieve all categories."""
    if request.method != "GET":
        return JsonResponse({"error": "GET method required"}, status=405)

    categories = clean_docs(categories_col.find())
    return JsonResponse({"categories": categories}, status=200)


@csrf_exempt
def update_category(request, id):
    """PUT /categories/update/<id>/ — Update category by category_id."""
    if request.method != "PUT":
        return JsonResponse({"error": "PUT method required"}, status=405)

    data = parse_body(request)
    if not data:
        return JsonResponse({"error": "Invalid JSON body"}, status=400)

    result = categories_col.update_one(
        {"category_id": int(id)},
        {"$set": {
            "category_name": data.get("category_name"),
            "description": data.get("description"),
        }}
    )
    if result.matched_count == 0:
        return JsonResponse({"error": "Category not found"}, status=404)
    return JsonResponse({"message": "Category updated successfully"}, status=200)


@csrf_exempt
def delete_category(request, id):
    """DELETE /categories/delete/<id>/ — Delete category by category_id."""
    if request.method != "DELETE":
        return JsonResponse({"error": "DELETE method required"}, status=405)

    result = categories_col.delete_one({"category_id": int(id)})
    if result.deleted_count == 0:
        return JsonResponse({"error": "Category not found"}, status=404)
    return JsonResponse({"message": "Category deleted successfully"}, status=200)


# ═══════════════════════════════════════════════════════════════════════════════
# MODULE 3 — PRODUCT MANAGEMENT
# ═══════════════════════════════════════════════════════════════════════════════

@csrf_exempt
def add_product(request):
    """POST /products/add/ — Add a new product."""
    if request.method != "POST":
        return JsonResponse({"error": "POST method required"}, status=405)

    data = parse_body(request)
    if not data:
        return JsonResponse({"error": "Invalid JSON body"}, status=400)

    product = {
        "product_id": get_next_id("product_id"),
        "product_name": data.get("product_name", ""),
        "category": data.get("category", ""),
        "brand": data.get("brand", ""),
        "price": float(data.get("price", 0)),
        "stock": int(data.get("stock", 0)),
        "image_url": data.get("image_url", ""),
        "description": data.get("description", ""),
    }
    products_col.insert_one(product)
    return JsonResponse({"message": "Product added successfully", "product": clean_doc(product)}, status=201)


@csrf_exempt
def get_products(request):
    """GET /products/ — Retrieve all products. Optional ?category= filter."""
    if request.method != "GET":
        return JsonResponse({"error": "GET method required"}, status=405)

    category = request.GET.get("category")
    query = {}
    if category:
        query["category"] = category

    products = clean_docs(products_col.find(query))
    return JsonResponse({"products": products}, status=200)


@csrf_exempt
def update_product(request, id):
    """PUT /products/update/<id>/ — Update product by product_id."""
    if request.method != "PUT":
        return JsonResponse({"error": "PUT method required"}, status=405)

    data = parse_body(request)
    if not data:
        return JsonResponse({"error": "Invalid JSON body"}, status=400)

    update_fields = {}
    for field in ["product_name", "category", "brand", "price", "stock", "image_url", "description"]:
        if field in data:
            if field == "price":
                update_fields[field] = float(data[field])
            elif field == "stock":
                update_fields[field] = int(data[field])
            else:
                update_fields[field] = data[field]

    result = products_col.update_one(
        {"product_id": int(id)},
        {"$set": update_fields}
    )
    if result.matched_count == 0:
        return JsonResponse({"error": "Product not found"}, status=404)
    return JsonResponse({"message": "Product updated successfully"}, status=200)


@csrf_exempt
def delete_product(request, id):
    """DELETE /products/delete/<id>/ — Delete product by product_id."""
    if request.method != "DELETE":
        return JsonResponse({"error": "DELETE method required"}, status=405)

    result = products_col.delete_one({"product_id": int(id)})
    if result.deleted_count == 0:
        return JsonResponse({"error": "Product not found"}, status=404)
    return JsonResponse({"message": "Product deleted successfully"}, status=200)


# ═══════════════════════════════════════════════════════════════════════════════
# MODULE 4 — SHOPPING CART MANAGEMENT
# ═══════════════════════════════════════════════════════════════════════════════

@csrf_exempt
def add_to_cart(request):
    """POST /cart/add/ — Add item to shopping cart."""
    if request.method != "POST":
        return JsonResponse({"error": "POST method required"}, status=405)

    data = parse_body(request)
    if not data:
        return JsonResponse({"error": "Invalid JSON body"}, status=400)

    price = float(data.get("price", 0))
    quantity = int(data.get("quantity", 1))

    cart_item = {
        "cart_id": get_next_id("cart_id"),
        "customer_name": data.get("customer_name", ""),
        "product_name": data.get("product_name", ""),
        "quantity": quantity,
        "price": price,
        "total_price": price * quantity,
    }
    cart_col.insert_one(cart_item)
    return JsonResponse({"message": "Item added to cart", "cart_item": clean_doc(cart_item)}, status=201)


@csrf_exempt
def get_cart(request):
    """GET /cart/ — Retrieve cart items. Optional ?customer= filter."""
    if request.method != "GET":
        return JsonResponse({"error": "GET method required"}, status=405)

    customer = request.GET.get("customer")
    query = {}
    if customer:
        query["customer_name"] = customer

    items = clean_docs(cart_col.find(query))
    return JsonResponse({"cart_items": items}, status=200)


@csrf_exempt
def update_cart(request, id):
    """PUT /cart/update/<id>/ — Update cart item quantity by cart_id."""
    if request.method != "PUT":
        return JsonResponse({"error": "PUT method required"}, status=405)

    data = parse_body(request)
    if not data:
        return JsonResponse({"error": "Invalid JSON body"}, status=400)

    quantity = int(data.get("quantity", 1))
    price = float(data.get("price", 0))

    # If price not provided, get it from existing cart item
    if price == 0:
        existing = cart_col.find_one({"cart_id": int(id)})
        if existing:
            price = existing.get("price", 0)

    result = cart_col.update_one(
        {"cart_id": int(id)},
        {"$set": {
            "quantity": quantity,
            "total_price": price * quantity,
        }}
    )
    if result.matched_count == 0:
        return JsonResponse({"error": "Cart item not found"}, status=404)
    return JsonResponse({"message": "Cart updated successfully"}, status=200)


@csrf_exempt
def delete_cart(request, id):
    """DELETE /cart/delete/<id>/ — Remove item from cart by cart_id."""
    if request.method != "DELETE":
        return JsonResponse({"error": "DELETE method required"}, status=405)

    result = cart_col.delete_one({"cart_id": int(id)})
    if result.deleted_count == 0:
        return JsonResponse({"error": "Cart item not found"}, status=404)
    return JsonResponse({"message": "Item removed from cart"}, status=200)


# ═══════════════════════════════════════════════════════════════════════════════
# MODULE 5 — ORDER MANAGEMENT
# ═══════════════════════════════════════════════════════════════════════════════

@csrf_exempt
def add_order(request):
    """POST /orders/add/ — Place a new order."""
    if request.method != "POST":
        return JsonResponse({"error": "POST method required"}, status=405)

    data = parse_body(request)
    if not data:
        return JsonResponse({"error": "Invalid JSON body"}, status=400)

    order = {
        "order_id": get_next_id("order_id"),
        "customer_name": data.get("customer_name", ""),
        "order_date": data.get("order_date", str(date.today())),
        "total_amount": float(data.get("total_amount", 0)),
        "payment_method": data.get("payment_method", ""),
        "payment_status": data.get("payment_status", "Pending"),
        "delivery_status": data.get("delivery_status", "Processing"),
    }
    orders_col.insert_one(order)

    # Clear customer's cart after placing order
    cart_col.delete_many({"customer_name": data.get("customer_name")})

    return JsonResponse({"message": "Order placed successfully", "order": clean_doc(order)}, status=201)


@csrf_exempt
def get_orders(request):
    """GET /orders/ — Retrieve all orders. Optional ?customer= filter."""
    if request.method != "GET":
        return JsonResponse({"error": "GET method required"}, status=405)

    customer = request.GET.get("customer")
    query = {}
    if customer:
        query["customer_name"] = customer

    orders = clean_docs(orders_col.find())
    if customer:
        orders = clean_docs(orders_col.find(query))

    return JsonResponse({"orders": orders}, status=200)


@csrf_exempt
def update_order(request, id):
    """PUT /orders/update/<id>/ — Update order status by order_id."""
    if request.method != "PUT":
        return JsonResponse({"error": "PUT method required"}, status=405)

    data = parse_body(request)
    if not data:
        return JsonResponse({"error": "Invalid JSON body"}, status=400)

    update_fields = {}
    for field in ["payment_status", "delivery_status", "payment_method", "total_amount"]:
        if field in data:
            update_fields[field] = data[field]

    result = orders_col.update_one(
        {"order_id": int(id)},
        {"$set": update_fields}
    )
    if result.matched_count == 0:
        return JsonResponse({"error": "Order not found"}, status=404)
    return JsonResponse({"message": "Order updated successfully"}, status=200)


@csrf_exempt
def delete_order(request, id):
    """DELETE /orders/delete/<id>/ — Delete order by order_id."""
    if request.method != "DELETE":
        return JsonResponse({"error": "DELETE method required"}, status=405)

    result = orders_col.delete_one({"order_id": int(id)})
    if result.deleted_count == 0:
        return JsonResponse({"error": "Order not found"}, status=404)
    return JsonResponse({"message": "Order deleted successfully"}, status=200)


# ═══════════════════════════════════════════════════════════════════════════════
# UTILITY — DASHBOARD STATS
# ═══════════════════════════════════════════════════════════════════════════════

@csrf_exempt
def dashboard_stats(request):
    """GET /dashboard/stats/ — Get statistics for dashboard."""
    if request.method != "GET":
        return JsonResponse({"error": "GET method required"}, status=405)

    customer = request.GET.get("customer")

    stats = {
        "total_customers": customers_col.count_documents({}),
        "total_categories": categories_col.count_documents({}),
        "total_products": products_col.count_documents({}),
        "total_orders": orders_col.count_documents({}),
        "total_cart_items": cart_col.count_documents({}),
    }

    # If customer name is provided, add customer-specific stats
    if customer:
        customer_query = {"customer_name": customer}
        all_customer_orders = list(orders_col.find(customer_query))
        stats["customer_total_orders"] = len(all_customer_orders)
        stats["customer_active_orders"] = len([
            o for o in all_customer_orders
            if o.get("delivery_status") not in ["Delivered", "Cancelled"]
        ])
        stats["customer_delivered_orders"] = len([
            o for o in all_customer_orders
            if o.get("delivery_status") == "Delivered"
        ])

    return JsonResponse({"stats": stats}, status=200)


@csrf_exempt
def seed_database(request):
    """POST /seed/ — Seed the database with sample data."""
    if request.method != "POST":
        return JsonResponse({"error": "POST method required"}, status=405)
    seed_data()
    return JsonResponse({"message": "Database seeded successfully"}, status=200)
