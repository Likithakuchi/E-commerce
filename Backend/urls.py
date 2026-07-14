"""
urls.py - Django Project Configuration & URL Routing
E-Commerce Application - Standalone Django Server
"""

import os
import sys
import django
from django.conf import settings

# ─── Django Settings Configuration ────────────────────────────────────────────
# Add Backend directory to Python path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='ecommerce-secret-key-2026-super-secure',
        ROOT_URLCONF=__name__,
        ALLOWED_HOSTS=['*'],
        INSTALLED_APPS=[
            'django.contrib.contenttypes',
            'django.contrib.auth',
        ],
        MIDDLEWARE=[
            'django.middleware.common.CommonMiddleware',
        ],
        DATABASES={},  # Not using Django ORM — MongoDB via PyMongo
    )

django.setup()

# ─── CORS Middleware ──────────────────────────────────────────────────────────
from django.utils.deprecation import MiddlewareMixin

class CORSMiddleware(MiddlewareMixin):
    """Add CORS headers to all responses."""
    def process_response(self, request, response):
        response["Access-Control-Allow-Origin"] = "*"
        response["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
        response["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
        return response

    def process_request(self, request):
        if request.method == "OPTIONS":
            from django.http import JsonResponse
            response = JsonResponse({"message": "OK"})
            response["Access-Control-Allow-Origin"] = "*"
            response["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
            response["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
            return response

# Inject CORS middleware
settings.MIDDLEWARE.insert(0, f'{__name__}.CORSMiddleware')

# ─── URL Routing ──────────────────────────────────────────────────────────────
from django.urls import path
from views import (
    # Customer APIs
    add_customer, get_customers, update_customer, delete_customer, login_customer,
    # Category APIs
    add_category, get_categories, update_category, delete_category,
    # Product APIs
    add_product, get_products, update_product, delete_product,
    # Cart APIs
    add_to_cart, get_cart, update_cart, delete_cart,
    # Order APIs
    add_order, get_orders, update_order, delete_order,
    # Utility APIs
    dashboard_stats, seed_database,
)

urlpatterns = [
    # ── Customer Endpoints ────────────────────────────────────────────────
    path('customers/add/', add_customer, name='add_customer'),
    path('customers/', get_customers, name='get_customers'),
    path('customers/update/<int:id>/', update_customer, name='update_customer'),
    path('customers/delete/<int:id>/', delete_customer, name='delete_customer'),
    path('customers/login/', login_customer, name='login_customer'),

    # ── Category Endpoints ────────────────────────────────────────────────
    path('categories/add/', add_category, name='add_category'),
    path('categories/', get_categories, name='get_categories'),
    path('categories/update/<int:id>/', update_category, name='update_category'),
    path('categories/delete/<int:id>/', delete_category, name='delete_category'),

    # ── Product Endpoints ─────────────────────────────────────────────────
    path('products/add/', add_product, name='add_product'),
    path('products/', get_products, name='get_products'),
    path('products/update/<int:id>/', update_product, name='update_product'),
    path('products/delete/<int:id>/', delete_product, name='delete_product'),

    # ── Cart Endpoints ────────────────────────────────────────────────────
    path('cart/add/', add_to_cart, name='add_to_cart'),
    path('cart/', get_cart, name='get_cart'),
    path('cart/update/<int:id>/', update_cart, name='update_cart'),
    path('cart/delete/<int:id>/', delete_cart, name='delete_cart'),

    # ── Order Endpoints ───────────────────────────────────────────────────
    path('orders/add/', add_order, name='add_order'),
    path('orders/', get_orders, name='get_orders'),
    path('orders/update/<int:id>/', update_order, name='update_order'),
    path('orders/delete/<int:id>/', delete_order, name='delete_order'),

    # ── Utility Endpoints ─────────────────────────────────────────────────
    path('dashboard/stats/', dashboard_stats, name='dashboard_stats'),
    path('seed/', seed_database, name='seed_database'),
]


# ─── Run Server ───────────────────────────────────────────────────────────────
if __name__ == '__main__':
    from django.core.management import execute_from_command_line
    # Default: python urls.py runserver 8000
    if len(sys.argv) == 1:
        sys.argv += ['runserver', '8000']
    execute_from_command_line(sys.argv)
