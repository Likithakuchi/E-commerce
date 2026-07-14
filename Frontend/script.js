/**
 * script.js - E-Commerce Application JavaScript
 * API Service Layer, Authentication, Cart, Orders, Dashboard, and UI Utilities
 */

// ═══════════════════════════════════════════════════════════════════════════════
// CONFIGURATION
// ═══════════════════════════════════════════════════════════════════════════════
const API_BASE = 'http://localhost:8000';

// ═══════════════════════════════════════════════════════════════════════════════
// API SERVICE LAYER
// ═══════════════════════════════════════════════════════════════════════════════
const API = {
    async request(endpoint, method = 'GET', data = null) {
        const options = {
            method,
            headers: { 'Content-Type': 'application/json' },
        };
        if (data) options.body = JSON.stringify(data);

        try {
            const response = await fetch(`${API_BASE}${endpoint}`, options);
            const result = await response.json();
            if (!response.ok) {
                throw new Error(result.error || 'Request failed');
            }
            return result;
        } catch (error) {
            if (error.message === 'Failed to fetch') {
                throw new Error('Server is not running. Please start the Django backend.');
            }
            throw error;
        }
    },

    // Customer APIs
    customers: {
        add: (data) => API.request('/customers/add/', 'POST', data),
        getAll: () => API.request('/customers/'),
        update: (id, data) => API.request(`/customers/update/${id}/`, 'PUT', data),
        delete: (id) => API.request(`/customers/delete/${id}/`, 'DELETE'),
        login: (data) => API.request('/customers/login/', 'POST', data),
    },

    // Category APIs
    categories: {
        add: (data) => API.request('/categories/add/', 'POST', data),
        getAll: () => API.request('/categories/'),
        update: (id, data) => API.request(`/categories/update/${id}/`, 'PUT', data),
        delete: (id) => API.request(`/categories/delete/${id}/`, 'DELETE'),
    },

    // Product APIs
    products: {
        add: (data) => API.request('/products/add/', 'POST', data),
        getAll: (category) => API.request(`/products/${category ? '?category=' + encodeURIComponent(category) : ''}`),
        update: (id, data) => API.request(`/products/update/${id}/`, 'PUT', data),
        delete: (id) => API.request(`/products/delete/${id}/`, 'DELETE'),
    },

    // Cart APIs
    cart: {
        add: (data) => API.request('/cart/add/', 'POST', data),
        getAll: (customer) => API.request(`/cart/${customer ? '?customer=' + encodeURIComponent(customer) : ''}`),
        update: (id, data) => API.request(`/cart/update/${id}/`, 'PUT', data),
        delete: (id) => API.request(`/cart/delete/${id}/`, 'DELETE'),
    },

    // Order APIs
    orders: {
        add: (data) => API.request('/orders/add/', 'POST', data),
        getAll: (customer) => API.request(`/orders/${customer ? '?customer=' + encodeURIComponent(customer) : ''}`),
        update: (id, data) => API.request(`/orders/update/${id}/`, 'PUT', data),
        delete: (id) => API.request(`/orders/delete/${id}/`, 'DELETE'),
    },

    // Dashboard
    dashboard: {
        stats: (customer) => API.request(`/dashboard/stats/${customer ? '?customer=' + encodeURIComponent(customer) : ''}`),
    },

    // Seed database
    seed: () => API.request('/seed/', 'POST'),
};


// ═══════════════════════════════════════════════════════════════════════════════
// AUTHENTICATION MODULE
// ═══════════════════════════════════════════════════════════════════════════════
const Auth = {
    getUser() {
        const user = localStorage.getItem('ecom_user');
        return user ? JSON.parse(user) : null;
    },

    setUser(user) {
        localStorage.setItem('ecom_user', JSON.stringify(user));
    },

    logout() {
        localStorage.removeItem('ecom_user');
        window.location.href = 'login.html';
    },

    isLoggedIn() {
        return !!this.getUser();
    },

    requireAuth() {
        if (!this.isLoggedIn()) {
            Toast.show('Please login to continue', 'warning');
            setTimeout(() => {
                window.location.href = 'login.html';
            }, 1000);
            return false;
        }
        return true;
    }
};


// ═══════════════════════════════════════════════════════════════════════════════
// TOAST NOTIFICATION SYSTEM
// ═══════════════════════════════════════════════════════════════════════════════
const Toast = {
    container: null,

    init() {
        if (!document.querySelector('.toast-container')) {
            this.container = document.createElement('div');
            this.container.className = 'toast-container';
            document.body.appendChild(this.container);
        } else {
            this.container = document.querySelector('.toast-container');
        }
    },

    show(message, type = 'info', duration = 3500) {
        if (!this.container) this.init();

        const icons = {
            success: '✓',
            error: '✕',
            warning: '⚠',
            info: 'ℹ',
        };

        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        toast.innerHTML = `
            <span class="toast-icon">${icons[type]}</span>
            <span class="toast-message">${message}</span>
            <button class="toast-close" onclick="this.parentElement.remove()">✕</button>
        `;

        this.container.appendChild(toast);

        setTimeout(() => {
            toast.classList.add('hiding');
            setTimeout(() => toast.remove(), 300);
        }, duration);
    }
};


// ═══════════════════════════════════════════════════════════════════════════════
// MODAL MANAGER
// ═══════════════════════════════════════════════════════════════════════════════
const Modal = {
    show(id) {
        const overlay = document.getElementById(id);
        if (overlay) {
            overlay.classList.add('active');
            document.body.style.overflow = 'hidden';
        }
    },

    hide(id) {
        const overlay = document.getElementById(id);
        if (overlay) {
            overlay.classList.remove('active');
            document.body.style.overflow = '';
        }
    },

    hideAll() {
        document.querySelectorAll('.modal-overlay').forEach(m => {
            m.classList.remove('active');
        });
        document.body.style.overflow = '';
    }
};


// ═══════════════════════════════════════════════════════════════════════════════
// NAVIGATION
// ═══════════════════════════════════════════════════════════════════════════════
const Nav = {
    init() {
        // Highlight active page
        const currentPage = window.location.pathname.split('/').pop() || 'index.html';
        document.querySelectorAll('.nav-links a').forEach(link => {
            const href = link.getAttribute('href');
            if (href === currentPage) {
                link.classList.add('active');
            }
        });

        // Navbar scroll effect
        window.addEventListener('scroll', () => {
            const navbar = document.querySelector('.navbar');
            if (navbar) {
                navbar.classList.toggle('scrolled', window.scrollY > 50);
            }
        });

        // Mobile menu toggle
        const toggle = document.querySelector('.nav-mobile-toggle');
        const links = document.querySelector('.nav-links');
        if (toggle && links) {
            toggle.addEventListener('click', () => {
                links.classList.toggle('open');
            });
        }

        // Update auth UI
        this.updateAuthUI();

        // Update cart badge
        this.updateCartBadge();
    },

    updateAuthUI() {
        const user = Auth.getUser();
        const authActions = document.querySelector('.nav-auth-actions');
        if (!authActions) return;

        if (user) {
            authActions.innerHTML = `
                <span class="user-greeting">Hi, <strong>${user.full_name.split(' ')[0]}</strong></span>
                <button class="btn btn-secondary btn-sm" onclick="Auth.logout()">Logout</button>
            `;
        } else {
            authActions.innerHTML = `
                <a href="login.html" class="btn btn-secondary btn-sm">Login</a>
                <a href="register.html" class="btn btn-primary btn-sm">Register</a>
            `;
        }
    },

    async updateCartBadge() {
        const badge = document.querySelector('.cart-badge');
        if (!badge) return;

        const user = Auth.getUser();
        if (!user) {
            badge.textContent = '0';
            return;
        }

        try {
            const result = await API.cart.getAll(user.full_name);
            badge.textContent = result.cart_items ? result.cart_items.length : '0';
        } catch {
            badge.textContent = '0';
        }
    }
};


// ═══════════════════════════════════════════════════════════════════════════════
// UTILITY FUNCTIONS
// ═══════════════════════════════════════════════════════════════════════════════
function formatPrice(price) {
    return '₹' + Number(price).toLocaleString('en-IN');
}

function getDeliveryBadgeClass(status) {
    const map = {
        'Processing': 'badge-processing',
        'Packed': 'badge-packed',
        'Shipped': 'badge-shipped',
        'Out for Delivery': 'badge-out-for-delivery',
        'Delivered': 'badge-delivered',
        'Cancelled': 'badge-cancelled',
    };
    return map[status] || 'badge-processing';
}

function getPaymentBadgeClass(status) {
    const map = {
        'Pending': 'badge-pending',
        'Paid': 'badge-paid',
        'Failed': 'badge-failed',
    };
    return map[status] || 'badge-pending';
}

function getCategoryIcon(category) {
    const icons = {
        'Electronics': '📱',
        'Fashion': '👗',
        'Home & Kitchen': '🏠',
        'Books': '📚',
        'Sports': '⚽',
    };
    return icons[category] || '📦';
}

function showLoading(containerId) {
    const container = document.getElementById(containerId);
    if (container) {
        container.innerHTML = `
            <div class="loading-spinner">
                <div class="spinner"></div>
            </div>
        `;
    }
}

function showEmpty(containerId, icon, title, message, actionHtml = '') {
    const container = document.getElementById(containerId);
    if (container) {
        container.innerHTML = `
            <div class="empty-state">
                <div class="empty-icon">${icon}</div>
                <h3>${title}</h3>
                <p>${message}</p>
                ${actionHtml}
            </div>
        `;
    }
}


// ═══════════════════════════════════════════════════════════════════════════════
// HOME PAGE MODULE
// ═══════════════════════════════════════════════════════════════════════════════
const HomePage = {
    async init() {
        await this.loadFeaturedProducts();
        await this.loadCategories();
    },

    async loadFeaturedProducts() {
        const container = document.getElementById('featured-products');
        if (!container) return;

        showLoading('featured-products');

        try {
            const result = await API.products.getAll();
            const products = result.products.slice(0, 4);

            if (products.length === 0) {
                showEmpty('featured-products', '🛍️', 'No Products Yet', 'Products will appear here soon');
                return;
            }

            container.innerHTML = products.map((p, i) => `
                <div class="product-card animate-in" style="animation-delay: ${i * 0.1}s">
                    <div class="product-image">
                        <img src="${p.image_url}" alt="${p.product_name}" onerror="this.src='https://via.placeholder.com/400x300/1a1a2e/6c5ce7?text=${encodeURIComponent(p.product_name)}'">
                        <span class="product-category-tag">${p.category}</span>
                    </div>
                    <div class="product-info">
                        <div class="product-brand">${p.brand}</div>
                        <div class="product-name">${p.product_name}</div>
                        <div class="product-description">${p.description}</div>
                        <div class="product-footer">
                            <span class="product-price">${formatPrice(p.price)}</span>
                            <div class="product-actions">
                                <button class="btn btn-primary btn-sm" onclick="addToCart(${p.product_id}, '${p.product_name}', ${p.price})">🛒 Add</button>
                            </div>
                        </div>
                    </div>
                </div>
            `).join('');
        } catch (error) {
            showEmpty('featured-products', '⚠️', 'Connection Error', error.message);
        }
    },

    async loadCategories() {
        const container = document.getElementById('categories-grid');
        if (!container) return;

        try {
            const result = await API.categories.getAll();
            const categories = result.categories;

            if (categories.length === 0) return;

            container.innerHTML = categories.map((c, i) => `
                <div class="category-card animate-in" style="animation-delay: ${i * 0.08}s" onclick="window.location.href='products.html?category=${encodeURIComponent(c.category_name)}'">
                    <div class="category-icon">${getCategoryIcon(c.category_name)}</div>
                    <div class="category-name">${c.category_name}</div>
                    <div class="category-desc">${c.description}</div>
                </div>
            `).join('');
        } catch (error) {
            console.log('Could not load categories:', error.message);
        }
    }
};


// ═══════════════════════════════════════════════════════════════════════════════
// PRODUCTS PAGE MODULE
// ═══════════════════════════════════════════════════════════════════════════════
const ProductsPage = {
    allProducts: [],
    activeCategory: 'All',

    async init() {
        await this.loadCategories();
        await this.loadProducts();
        this.initSearch();

        // Check URL params for category filter
        const params = new URLSearchParams(window.location.search);
        const category = params.get('category');
        if (category) {
            this.filterByCategory(category);
        }
    },

    async loadCategories() {
        const container = document.getElementById('category-filters');
        if (!container) return;

        try {
            const result = await API.categories.getAll();
            const categories = result.categories;

            container.innerHTML = `
                <button class="filter-btn active" onclick="ProductsPage.filterByCategory('All')">All</button>
                ${categories.map(c => `
                    <button class="filter-btn" onclick="ProductsPage.filterByCategory('${c.category_name}')">${c.category_name}</button>
                `).join('')}
            `;
        } catch (error) {
            console.log('Could not load categories');
        }
    },

    async loadProducts(category = null) {
        const container = document.getElementById('products-grid');
        if (!container) return;

        showLoading('products-grid');

        try {
            const result = await API.products.getAll(category === 'All' ? null : category);
            this.allProducts = result.products;
            this.renderProducts(this.allProducts);
        } catch (error) {
            showEmpty('products-grid', '⚠️', 'Connection Error', error.message);
        }
    },

    renderProducts(products) {
        const container = document.getElementById('products-grid');
        if (!container) return;

        if (products.length === 0) {
            showEmpty('products-grid', '🔍', 'No Products Found', 'Try adjusting your filters or search');
            return;
        }

        container.innerHTML = products.map((p, i) => {
            let stockClass = 'in-stock';
            let stockText = `${p.stock} in stock`;
            if (p.stock <= 0) { stockClass = 'out-of-stock'; stockText = 'Out of stock'; }
            else if (p.stock <= 10) { stockClass = 'low-stock'; stockText = `Only ${p.stock} left!`; }

            return `
                <div class="product-card animate-in" style="animation-delay: ${(i % 8) * 0.05}s">
                    <div class="product-image">
                        <img src="${p.image_url}" alt="${p.product_name}" onerror="this.src='https://via.placeholder.com/400x300/1a1a2e/6c5ce7?text=${encodeURIComponent(p.product_name)}'">
                        <span class="product-category-tag">${p.category}</span>
                    </div>
                    <div class="product-info">
                        <div class="product-brand">${p.brand}</div>
                        <div class="product-name">${p.product_name}</div>
                        <div class="product-description">${p.description}</div>
                        <div class="product-footer">
                            <span class="product-price">${formatPrice(p.price)}</span>
                            <div class="product-actions">
                                <button class="btn btn-secondary btn-sm" onclick='showProductDetail(${JSON.stringify(p).replace(/'/g, "\\'")})'>👁 View</button>
                                <button class="btn btn-primary btn-sm" onclick="addToCart(${p.product_id}, '${p.product_name.replace(/'/g, "\\'")}', ${p.price})" ${p.stock <= 0 ? 'disabled' : ''}>🛒 Add</button>
                            </div>
                        </div>
                        <div class="stock-info ${stockClass}">${stockText}</div>
                    </div>
                </div>
            `;
        }).join('');
    },

    filterByCategory(category) {
        this.activeCategory = category;

        // Update filter buttons
        document.querySelectorAll('.filter-btn').forEach(btn => {
            btn.classList.toggle('active', btn.textContent === category);
        });

        if (category === 'All') {
            this.renderProducts(this.allProducts);
        } else {
            const filtered = this.allProducts.filter(p => p.category === category);
            this.renderProducts(filtered);
        }
    },

    initSearch() {
        const searchInput = document.getElementById('product-search');
        if (!searchInput) return;

        searchInput.addEventListener('input', (e) => {
            const query = e.target.value.toLowerCase();
            let filtered = this.allProducts;

            if (this.activeCategory !== 'All') {
                filtered = filtered.filter(p => p.category === this.activeCategory);
            }

            if (query) {
                filtered = filtered.filter(p =>
                    p.product_name.toLowerCase().includes(query) ||
                    p.brand.toLowerCase().includes(query) ||
                    p.description.toLowerCase().includes(query)
                );
            }

            this.renderProducts(filtered);
        });
    }
};


// ═══════════════════════════════════════════════════════════════════════════════
// CART MODULE
// ═══════════════════════════════════════════════════════════════════════════════
async function addToCart(productId, productName, price) {
    if (!Auth.requireAuth()) return;

    const user = Auth.getUser();
    try {
        await API.cart.add({
            customer_name: user.full_name,
            product_name: productName,
            quantity: 1,
            price: price
        });
        Toast.show(`${productName} added to cart!`, 'success');
        Nav.updateCartBadge();
    } catch (error) {
        Toast.show(error.message, 'error');
    }
}

const CartPage = {
    cartItems: [],

    async init() {
        if (!Auth.requireAuth()) return;
        await this.loadCart();
    },

    async loadCart() {
        const container = document.getElementById('cart-items');
        if (!container) return;

        showLoading('cart-items');

        const user = Auth.getUser();
        try {
            const result = await API.cart.getAll(user.full_name);
            this.cartItems = result.cart_items;

            if (this.cartItems.length === 0) {
                showEmpty('cart-items', '🛒', 'Your cart is empty', 'Browse products and add items to your cart',
                    '<a href="products.html" class="btn btn-primary">Browse Products</a>');
                this.updateSummary();
                return;
            }

            container.innerHTML = this.cartItems.map(item => `
                <div class="cart-item animate-in" id="cart-item-${item.cart_id}">
                    <div class="cart-item-image">
                        <img src="https://via.placeholder.com/100x100/1a1a2e/6c5ce7?text=${encodeURIComponent(item.product_name.substring(0, 8))}" alt="${item.product_name}">
                    </div>
                    <div class="cart-item-info">
                        <div class="cart-item-name">${item.product_name}</div>
                        <div class="cart-item-price">${formatPrice(item.price)} each</div>
                    </div>
                    <div class="cart-item-quantity">
                        <button class="qty-btn" onclick="CartPage.updateQty(${item.cart_id}, ${item.quantity - 1}, ${item.price})">−</button>
                        <span class="qty-value">${item.quantity}</span>
                        <button class="qty-btn" onclick="CartPage.updateQty(${item.cart_id}, ${item.quantity + 1}, ${item.price})">+</button>
                    </div>
                    <div class="cart-item-total">${formatPrice(item.total_price)}</div>
                    <button class="cart-item-remove" onclick="CartPage.removeItem(${item.cart_id})">🗑</button>
                </div>
            `).join('');

            this.updateSummary();
        } catch (error) {
            showEmpty('cart-items', '⚠️', 'Error Loading Cart', error.message);
        }
    },

    updateSummary() {
        const subtotal = this.cartItems.reduce((sum, item) => sum + item.total_price, 0);
        const shipping = subtotal > 0 ? (subtotal > 999 ? 0 : 99) : 0;
        const total = subtotal + shipping;

        const summaryEl = document.getElementById('cart-summary-content');
        if (summaryEl) {
            summaryEl.innerHTML = `
                <div class="cart-summary-row">
                    <span>Subtotal (${this.cartItems.length} items)</span>
                    <span>${formatPrice(subtotal)}</span>
                </div>
                <div class="cart-summary-row">
                    <span>Shipping</span>
                    <span>${shipping === 0 ? 'FREE' : formatPrice(shipping)}</span>
                </div>
                <div class="cart-summary-row total">
                    <span>Total</span>
                    <span>${formatPrice(total)}</span>
                </div>
                <button class="btn btn-primary btn-lg" style="width:100%; margin-top: var(--space-lg);" 
                    onclick="window.location.href='checkout.html'" ${this.cartItems.length === 0 ? 'disabled' : ''}>
                    Proceed to Checkout →
                </button>
            `;
        }
    },

    async updateQty(cartId, newQty, price) {
        if (newQty <= 0) {
            this.removeItem(cartId);
            return;
        }

        try {
            await API.cart.update(cartId, { quantity: newQty, price });
            await this.loadCart();
            Nav.updateCartBadge();
        } catch (error) {
            Toast.show(error.message, 'error');
        }
    },

    async removeItem(cartId) {
        try {
            await API.cart.delete(cartId);
            Toast.show('Item removed from cart', 'info');
            await this.loadCart();
            Nav.updateCartBadge();
        } catch (error) {
            Toast.show(error.message, 'error');
        }
    }
};


// ═══════════════════════════════════════════════════════════════════════════════
// CHECKOUT MODULE
// ═══════════════════════════════════════════════════════════════════════════════
const CheckoutPage = {
    cartItems: [],
    selectedPayment: '',

    async init() {
        if (!Auth.requireAuth()) return;

        const user = Auth.getUser();

        // Pre-fill address
        const addressInput = document.getElementById('delivery-address');
        if (addressInput && user.address) {
            addressInput.value = user.address;
        }
        const nameInput = document.getElementById('delivery-name');
        if (nameInput && user.full_name) {
            nameInput.value = user.full_name;
        }
        const phoneInput = document.getElementById('delivery-phone');
        if (phoneInput && user.phone) {
            phoneInput.value = user.phone;
        }

        await this.loadOrderSummary();
        this.initPaymentMethods();
    },

    async loadOrderSummary() {
        const user = Auth.getUser();
        try {
            const result = await API.cart.getAll(user.full_name);
            this.cartItems = result.cart_items;

            const container = document.getElementById('order-summary-items');
            if (!container) return;

            if (this.cartItems.length === 0) {
                container.innerHTML = '<p style="color: var(--text-secondary); text-align: center; padding: 20px;">No items in cart</p>';
                return;
            }

            const subtotal = this.cartItems.reduce((sum, item) => sum + item.total_price, 0);
            const shipping = subtotal > 999 ? 0 : 99;
            const total = subtotal + shipping;

            container.innerHTML = `
                ${this.cartItems.map(item => `
                    <div class="order-summary-item">
                        <span>${item.product_name} × ${item.quantity}</span>
                        <span>${formatPrice(item.total_price)}</span>
                    </div>
                `).join('')}
                <div class="order-summary-item">
                    <span>Shipping</span>
                    <span>${shipping === 0 ? 'FREE' : formatPrice(shipping)}</span>
                </div>
                <div class="order-summary-item" style="font-weight: 800; font-size: 1.1rem; padding-top: 12px; border-top: 1px solid var(--border-color);">
                    <span>Total</span>
                    <span style="color: var(--accent-secondary);">${formatPrice(total)}</span>
                </div>
            `;

            // Update total display
            const totalEl = document.getElementById('checkout-total');
            if (totalEl) totalEl.textContent = formatPrice(total);

        } catch (error) {
            Toast.show(error.message, 'error');
        }
    },

    initPaymentMethods() {
        document.querySelectorAll('.payment-method').forEach(method => {
            method.addEventListener('click', () => {
                document.querySelectorAll('.payment-method').forEach(m => m.classList.remove('selected'));
                method.classList.add('selected');
                method.querySelector('input[type="radio"]').checked = true;
                this.selectedPayment = method.querySelector('input[type="radio"]').value;
            });
        });
    },

    async placeOrder() {
        if (!this.selectedPayment) {
            Toast.show('Please select a payment method', 'warning');
            return;
        }

        if (this.cartItems.length === 0) {
            Toast.show('Your cart is empty', 'warning');
            return;
        }

        const user = Auth.getUser();
        const subtotal = this.cartItems.reduce((sum, item) => sum + item.total_price, 0);
        const shipping = subtotal > 999 ? 0 : 99;
        const total = subtotal + shipping;

        try {
            const orderData = {
                customer_name: user.full_name,
                order_date: new Date().toISOString().split('T')[0],
                total_amount: total,
                payment_method: this.selectedPayment,
                payment_status: this.selectedPayment === 'Cash on Delivery' ? 'Pending' : 'Paid',
                delivery_status: 'Processing'
            };

            await API.orders.add(orderData);
            Toast.show('Order placed successfully! 🎉', 'success');
            Nav.updateCartBadge();

            setTimeout(() => {
                window.location.href = 'orders.html';
            }, 1500);
        } catch (error) {
            Toast.show(error.message, 'error');
        }
    }
};


// ═══════════════════════════════════════════════════════════════════════════════
// ORDERS PAGE MODULE
// ═══════════════════════════════════════════════════════════════════════════════
const OrdersPage = {
    async init() {
        if (!Auth.requireAuth()) return;
        await this.loadOrders();
    },

    async loadOrders() {
        const container = document.getElementById('orders-list');
        if (!container) return;

        showLoading('orders-list');

        const user = Auth.getUser();
        try {
            const result = await API.orders.getAll(user.full_name);
            const orders = result.orders;

            if (orders.length === 0) {
                showEmpty('orders-list', '📦', 'No Orders Yet', 'Place your first order today!',
                    '<a href="products.html" class="btn btn-primary">Shop Now</a>');
                return;
            }

            container.innerHTML = orders.map((order, i) => {
                const deliverySteps = ['Processing', 'Packed', 'Shipped', 'Out for Delivery', 'Delivered'];
                const currentStep = deliverySteps.indexOf(order.delivery_status);

                return `
                    <div class="order-card animate-in" style="animation-delay: ${i * 0.1}s">
                        <div class="order-header">
                            <div>
                                <span class="order-id">Order #${order.order_id}</span>
                                <span class="order-date" style="margin-left: 12px;">${order.order_date}</span>
                            </div>
                            <div style="display: flex; gap: 8px;">
                                <span class="badge ${getPaymentBadgeClass(order.payment_status)}">${order.payment_status}</span>
                                <span class="badge ${getDeliveryBadgeClass(order.delivery_status)}">${order.delivery_status}</span>
                            </div>
                        </div>
                        <div class="order-details">
                            <div class="order-detail-item">
                                <span class="order-detail-label">Customer</span>
                                <span class="order-detail-value">${order.customer_name}</span>
                            </div>
                            <div class="order-detail-item">
                                <span class="order-detail-label">Total Amount</span>
                                <span class="order-detail-value" style="color: var(--accent-secondary);">${formatPrice(order.total_amount)}</span>
                            </div>
                            <div class="order-detail-item">
                                <span class="order-detail-label">Payment Method</span>
                                <span class="order-detail-value">${order.payment_method}</span>
                            </div>
                        </div>
                        ${order.delivery_status !== 'Cancelled' ? `
                        <div class="delivery-tracker">
                            ${deliverySteps.map((step, idx) => `
                                <div class="tracker-step ${idx <= currentStep ? (idx === currentStep ? 'active' : 'completed') : ''}">
                                    <div class="tracker-dot">${idx < currentStep ? '✓' : (idx === currentStep ? '●' : '')}</div>
                                    <span class="tracker-label">${step}</span>
                                </div>
                            `).join('')}
                        </div>
                        ` : ''}
                    </div>
                `;
            }).join('');
        } catch (error) {
            showEmpty('orders-list', '⚠️', 'Error Loading Orders', error.message);
        }
    }
};


// ═══════════════════════════════════════════════════════════════════════════════
// PRODUCT DETAIL MODAL
// ═══════════════════════════════════════════════════════════════════════════════
function showProductDetail(product) {
    const modalHTML = `
        <div class="modal-overlay active product-detail-modal" id="product-detail-modal" onclick="if(event.target===this)Modal.hide('product-detail-modal')">
            <div class="modal">
                <div class="modal-header">
                    <h2>Product Details</h2>
                    <button class="modal-close" onclick="Modal.hide('product-detail-modal')">✕</button>
                </div>
                <div class="product-detail-content">
                    <div class="product-detail-image">
                        <img src="${product.image_url}" alt="${product.product_name}" onerror="this.src='https://via.placeholder.com/400x300/1a1a2e/6c5ce7?text=${encodeURIComponent(product.product_name)}'">
                    </div>
                    <div class="product-detail-info">
                        <span class="detail-category">${product.category}</span>
                        <h3 class="detail-name">${product.product_name}</h3>
                        <span class="detail-brand">by ${product.brand}</span>
                        <span class="detail-price">${formatPrice(product.price)}</span>
                        <p class="detail-description">${product.description}</p>
                        <span class="detail-stock stock-info ${product.stock > 10 ? 'in-stock' : (product.stock > 0 ? 'low-stock' : 'out-of-stock')}">
                            ${product.stock > 0 ? `${product.stock} in stock` : 'Out of stock'}
                        </span>
                        <button class="btn btn-primary btn-lg" style="margin-top: 12px;" 
                            onclick="addToCart(${product.product_id}, '${product.product_name.replace(/'/g, "\\'")}', ${product.price}); Modal.hide('product-detail-modal');"
                            ${product.stock <= 0 ? 'disabled' : ''}>
                            🛒 Add to Cart
                        </button>
                    </div>
                </div>
            </div>
        </div>
    `;

    // Remove existing modal if any
    const existing = document.getElementById('product-detail-modal');
    if (existing) existing.remove();

    document.body.insertAdjacentHTML('beforeend', modalHTML);
    document.body.style.overflow = 'hidden';
}


// ═══════════════════════════════════════════════════════════════════════════════
// DASHBOARD MODULE
// ═══════════════════════════════════════════════════════════════════════════════
const DashboardPage = {
    currentRole: 'customer',
    currentTab: 'customers',

    async init() {
        if (!Auth.requireAuth()) return;
        await this.loadStats();
        this.setRole('customer');
    },

    async loadStats() {
        const user = Auth.getUser();
        try {
            const result = await API.dashboard.stats(user.full_name);
            const stats = result.stats;

            // Customer stats
            const customerStats = document.getElementById('customer-stats');
            if (customerStats) {
                customerStats.innerHTML = `
                    <div class="stat-card animate-in">
                        <div class="stat-icon">📦</div>
                        <div class="stat-value">${stats.customer_total_orders || 0}</div>
                        <div class="stat-label">Total Orders</div>
                    </div>
                    <div class="stat-card animate-in">
                        <div class="stat-icon">🚀</div>
                        <div class="stat-value">${stats.customer_active_orders || 0}</div>
                        <div class="stat-label">Active Orders</div>
                    </div>
                    <div class="stat-card animate-in">
                        <div class="stat-icon">✅</div>
                        <div class="stat-value">${stats.customer_delivered_orders || 0}</div>
                        <div class="stat-label">Delivered</div>
                    </div>
                `;
            }

            // Admin stats
            const adminStats = document.getElementById('admin-stats');
            if (adminStats) {
                adminStats.innerHTML = `
                    <div class="stat-card animate-in">
                        <div class="stat-icon">👥</div>
                        <div class="stat-value">${stats.total_customers}</div>
                        <div class="stat-label">Total Customers</div>
                    </div>
                    <div class="stat-card animate-in">
                        <div class="stat-icon">📂</div>
                        <div class="stat-value">${stats.total_categories}</div>
                        <div class="stat-label">Categories</div>
                    </div>
                    <div class="stat-card animate-in">
                        <div class="stat-icon">🛍️</div>
                        <div class="stat-value">${stats.total_products}</div>
                        <div class="stat-label">Products</div>
                    </div>
                    <div class="stat-card animate-in">
                        <div class="stat-icon">📦</div>
                        <div class="stat-value">${stats.total_orders}</div>
                        <div class="stat-label">Total Orders</div>
                    </div>
                `;
            }
        } catch (error) {
            Toast.show(error.message, 'error');
        }
    },

    setRole(role) {
        this.currentRole = role;
        document.querySelectorAll('.role-toggle button').forEach(btn => {
            btn.classList.toggle('active', btn.dataset.role === role);
        });
        document.getElementById('customer-dashboard').style.display = role === 'customer' ? 'block' : 'none';
        document.getElementById('admin-dashboard').style.display = role === 'admin' ? 'block' : 'none';

        if (role === 'admin') {
            this.switchTab('customers');
        }
    },

    switchTab(tab) {
        this.currentTab = tab;
        document.querySelectorAll('.dashboard-tab').forEach(t => {
            t.classList.toggle('active', t.dataset.tab === tab);
        });

        const loaders = {
            customers: () => this.loadCustomersTable(),
            categories: () => this.loadCategoriesTable(),
            products: () => this.loadProductsTable(),
            cart: () => this.loadCartTable(),
            orders: () => this.loadOrdersTable(),
        };

        if (loaders[tab]) loaders[tab]();
    },

    // ── Admin CRUD Tables ────────────────────────────────────────────────

    async loadCustomersTable() {
        const container = document.getElementById('admin-table-content');
        if (!container) return;

        try {
            const result = await API.customers.getAll();
            const customers = result.customers;

            container.innerHTML = `
                <div class="data-table-container">
                    <div class="data-table-header">
                        <h3>Customers Management</h3>
                    </div>
                    <table class="data-table">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Name</th>
                                <th>Email</th>
                                <th>Phone</th>
                                <th>Address</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${customers.map(c => `
                                <tr>
                                    <td>${c.customer_id}</td>
                                    <td style="color: var(--text-primary); font-weight: 600;">${c.full_name}</td>
                                    <td>${c.email}</td>
                                    <td>${c.phone}</td>
                                    <td>${c.address}</td>
                                    <td class="actions">
                                        <button class="btn btn-danger btn-sm" onclick="DashboardPage.deleteCustomer(${c.customer_id})">Delete</button>
                                    </td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            `;
        } catch (error) {
            container.innerHTML = `<p style="color: var(--danger);">${error.message}</p>`;
        }
    },

    async loadCategoriesTable() {
        const container = document.getElementById('admin-table-content');
        if (!container) return;

        try {
            const result = await API.categories.getAll();
            const categories = result.categories;

            container.innerHTML = `
                <div class="data-table-container">
                    <div class="data-table-header">
                        <h3>Categories Management</h3>
                        <button class="btn btn-primary btn-sm" onclick="DashboardPage.showAddCategoryModal()">+ Add Category</button>
                    </div>
                    <table class="data-table">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Name</th>
                                <th>Description</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${categories.map(c => `
                                <tr>
                                    <td>${c.category_id}</td>
                                    <td style="color: var(--text-primary); font-weight: 600;">${c.category_name}</td>
                                    <td>${c.description}</td>
                                    <td class="actions">
                                        <button class="btn btn-secondary btn-sm" onclick="DashboardPage.showEditCategoryModal(${c.category_id}, '${c.category_name.replace(/'/g, "\\'")}', '${c.description.replace(/'/g, "\\'")}')">Edit</button>
                                        <button class="btn btn-danger btn-sm" onclick="DashboardPage.deleteCategory(${c.category_id})">Delete</button>
                                    </td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            `;
        } catch (error) {
            container.innerHTML = `<p style="color: var(--danger);">${error.message}</p>`;
        }
    },

    async loadProductsTable() {
        const container = document.getElementById('admin-table-content');
        if (!container) return;

        try {
            const result = await API.products.getAll();
            const products = result.products;

            container.innerHTML = `
                <div class="data-table-container">
                    <div class="data-table-header">
                        <h3>Products Management</h3>
                        <button class="btn btn-primary btn-sm" onclick="DashboardPage.showAddProductModal()">+ Add Product</button>
                    </div>
                    <table class="data-table">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Name</th>
                                <th>Category</th>
                                <th>Brand</th>
                                <th>Price</th>
                                <th>Stock</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${products.map(p => `
                                <tr>
                                    <td>${p.product_id}</td>
                                    <td style="color: var(--text-primary); font-weight: 600;">${p.product_name}</td>
                                    <td>${p.category}</td>
                                    <td>${p.brand}</td>
                                    <td>${formatPrice(p.price)}</td>
                                    <td><span class="stock-info ${p.stock > 10 ? 'in-stock' : (p.stock > 0 ? 'low-stock' : 'out-of-stock')}">${p.stock}</span></td>
                                    <td class="actions">
                                        <button class="btn btn-secondary btn-sm" onclick='DashboardPage.showEditProductModal(${JSON.stringify(p).replace(/'/g, "&apos;")})'>Edit</button>
                                        <button class="btn btn-danger btn-sm" onclick="DashboardPage.deleteProduct(${p.product_id})">Delete</button>
                                    </td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            `;
        } catch (error) {
            container.innerHTML = `<p style="color: var(--danger);">${error.message}</p>`;
        }
    },

    async loadCartTable() {
        const container = document.getElementById('admin-table-content');
        if (!container) return;

        try {
            const result = await API.cart.getAll();
            const items = result.cart_items;

            container.innerHTML = `
                <div class="data-table-container">
                    <div class="data-table-header">
                        <h3>Shopping Cart Management</h3>
                    </div>
                    <table class="data-table">
                        <thead>
                            <tr>
                                <th>Cart ID</th>
                                <th>Customer</th>
                                <th>Product</th>
                                <th>Qty</th>
                                <th>Price</th>
                                <th>Total</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${items.length === 0 ? '<tr><td colspan="7" style="text-align:center; padding: 30px;">No cart items</td></tr>' : ''}
                            ${items.map(item => `
                                <tr>
                                    <td>${item.cart_id}</td>
                                    <td style="color: var(--text-primary); font-weight: 600;">${item.customer_name}</td>
                                    <td>${item.product_name}</td>
                                    <td>${item.quantity}</td>
                                    <td>${formatPrice(item.price)}</td>
                                    <td>${formatPrice(item.total_price)}</td>
                                    <td class="actions">
                                        <button class="btn btn-danger btn-sm" onclick="DashboardPage.deleteCartItem(${item.cart_id})">Delete</button>
                                    </td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            `;
        } catch (error) {
            container.innerHTML = `<p style="color: var(--danger);">${error.message}</p>`;
        }
    },

    async loadOrdersTable() {
        const container = document.getElementById('admin-table-content');
        if (!container) return;

        try {
            const result = await API.orders.getAll();
            const orders = result.orders;

            container.innerHTML = `
                <div class="data-table-container">
                    <div class="data-table-header">
                        <h3>Orders Management</h3>
                    </div>
                    <table class="data-table">
                        <thead>
                            <tr>
                                <th>Order ID</th>
                                <th>Customer</th>
                                <th>Date</th>
                                <th>Amount</th>
                                <th>Payment</th>
                                <th>Pay Status</th>
                                <th>Delivery</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${orders.map(o => `
                                <tr>
                                    <td>${o.order_id}</td>
                                    <td style="color: var(--text-primary); font-weight: 600;">${o.customer_name}</td>
                                    <td>${o.order_date}</td>
                                    <td>${formatPrice(o.total_amount)}</td>
                                    <td>${o.payment_method}</td>
                                    <td><span class="badge ${getPaymentBadgeClass(o.payment_status)}">${o.payment_status}</span></td>
                                    <td><span class="badge ${getDeliveryBadgeClass(o.delivery_status)}">${o.delivery_status}</span></td>
                                    <td class="actions">
                                        <button class="btn btn-secondary btn-sm" onclick="DashboardPage.showUpdateOrderModal(${o.order_id}, '${o.delivery_status}', '${o.payment_status}')">Update</button>
                                        <button class="btn btn-danger btn-sm" onclick="DashboardPage.deleteOrder(${o.order_id})">Delete</button>
                                    </td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            `;
        } catch (error) {
            container.innerHTML = `<p style="color: var(--danger);">${error.message}</p>`;
        }
    },

    // ── Modal Actions ────────────────────────────────────────────────────

    showAddCategoryModal() {
        this._showFormModal('Add Category', `
            <div class="form-group">
                <label>Category Name</label>
                <input type="text" id="modal-cat-name" placeholder="Enter category name">
            </div>
            <div class="form-group">
                <label>Description</label>
                <textarea id="modal-cat-desc" placeholder="Enter description"></textarea>
            </div>
        `, async () => {
            const name = document.getElementById('modal-cat-name').value;
            const desc = document.getElementById('modal-cat-desc').value;
            if (!name) { Toast.show('Category name is required', 'warning'); return; }
            await API.categories.add({ category_name: name, description: desc });
            Toast.show('Category added!', 'success');
            Modal.hideAll();
            this.loadCategoriesTable();
            this.loadStats();
        });
    },

    showEditCategoryModal(id, name, desc) {
        this._showFormModal('Edit Category', `
            <div class="form-group">
                <label>Category Name</label>
                <input type="text" id="modal-cat-name" value="${name}">
            </div>
            <div class="form-group">
                <label>Description</label>
                <textarea id="modal-cat-desc">${desc}</textarea>
            </div>
        `, async () => {
            const newName = document.getElementById('modal-cat-name').value;
            const newDesc = document.getElementById('modal-cat-desc').value;
            await API.categories.update(id, { category_name: newName, description: newDesc });
            Toast.show('Category updated!', 'success');
            Modal.hideAll();
            this.loadCategoriesTable();
        });
    },

    showAddProductModal() {
        this._showFormModal('Add Product', `
            <div class="form-group">
                <label>Product Name</label>
                <input type="text" id="modal-prod-name" placeholder="Product name">
            </div>
            <div class="form-group">
                <label>Category</label>
                <input type="text" id="modal-prod-category" placeholder="Category">
            </div>
            <div class="form-group">
                <label>Brand</label>
                <input type="text" id="modal-prod-brand" placeholder="Brand">
            </div>
            <div class="form-group">
                <label>Price</label>
                <input type="number" id="modal-prod-price" placeholder="Price">
            </div>
            <div class="form-group">
                <label>Stock</label>
                <input type="number" id="modal-prod-stock" placeholder="Stock quantity">
            </div>
            <div class="form-group">
                <label>Image URL</label>
                <input type="text" id="modal-prod-image" placeholder="Image URL">
            </div>
            <div class="form-group">
                <label>Description</label>
                <textarea id="modal-prod-desc" placeholder="Product description"></textarea>
            </div>
        `, async () => {
            const data = {
                product_name: document.getElementById('modal-prod-name').value,
                category: document.getElementById('modal-prod-category').value,
                brand: document.getElementById('modal-prod-brand').value,
                price: document.getElementById('modal-prod-price').value,
                stock: document.getElementById('modal-prod-stock').value,
                image_url: document.getElementById('modal-prod-image').value,
                description: document.getElementById('modal-prod-desc').value,
            };
            if (!data.product_name) { Toast.show('Product name is required', 'warning'); return; }
            await API.products.add(data);
            Toast.show('Product added!', 'success');
            Modal.hideAll();
            this.loadProductsTable();
            this.loadStats();
        });
    },

    showEditProductModal(product) {
        this._showFormModal('Edit Product', `
            <div class="form-group">
                <label>Product Name</label>
                <input type="text" id="modal-prod-name" value="${product.product_name}">
            </div>
            <div class="form-group">
                <label>Category</label>
                <input type="text" id="modal-prod-category" value="${product.category}">
            </div>
            <div class="form-group">
                <label>Brand</label>
                <input type="text" id="modal-prod-brand" value="${product.brand}">
            </div>
            <div class="form-group">
                <label>Price</label>
                <input type="number" id="modal-prod-price" value="${product.price}">
            </div>
            <div class="form-group">
                <label>Stock</label>
                <input type="number" id="modal-prod-stock" value="${product.stock}">
            </div>
            <div class="form-group">
                <label>Image URL</label>
                <input type="text" id="modal-prod-image" value="${product.image_url}">
            </div>
            <div class="form-group">
                <label>Description</label>
                <textarea id="modal-prod-desc">${product.description}</textarea>
            </div>
        `, async () => {
            const data = {
                product_name: document.getElementById('modal-prod-name').value,
                category: document.getElementById('modal-prod-category').value,
                brand: document.getElementById('modal-prod-brand').value,
                price: document.getElementById('modal-prod-price').value,
                stock: document.getElementById('modal-prod-stock').value,
                image_url: document.getElementById('modal-prod-image').value,
                description: document.getElementById('modal-prod-desc').value,
            };
            await API.products.update(product.product_id, data);
            Toast.show('Product updated!', 'success');
            Modal.hideAll();
            this.loadProductsTable();
        });
    },

    showUpdateOrderModal(orderId, currentDelivery, currentPayment) {
        this._showFormModal('Update Order Status', `
            <div class="form-group">
                <label>Delivery Status</label>
                <select id="modal-order-delivery">
                    ${['Processing', 'Packed', 'Shipped', 'Out for Delivery', 'Delivered', 'Cancelled'].map(s =>
                        `<option value="${s}" ${s === currentDelivery ? 'selected' : ''}>${s}</option>`
                    ).join('')}
                </select>
            </div>
            <div class="form-group">
                <label>Payment Status</label>
                <select id="modal-order-payment">
                    ${['Pending', 'Paid', 'Failed'].map(s =>
                        `<option value="${s}" ${s === currentPayment ? 'selected' : ''}>${s}</option>`
                    ).join('')}
                </select>
            </div>
        `, async () => {
            const delivery = document.getElementById('modal-order-delivery').value;
            const payment = document.getElementById('modal-order-payment').value;
            await API.orders.update(orderId, { delivery_status: delivery, payment_status: payment });
            Toast.show('Order updated!', 'success');
            Modal.hideAll();
            this.loadOrdersTable();
        });
    },

    // ── Delete Actions ───────────────────────────────────────────────────

    async deleteCustomer(id) {
        if (!confirm('Delete this customer?')) return;
        try {
            await API.customers.delete(id);
            Toast.show('Customer deleted', 'success');
            this.loadCustomersTable();
            this.loadStats();
        } catch (error) {
            Toast.show(error.message, 'error');
        }
    },

    async deleteCategory(id) {
        if (!confirm('Delete this category?')) return;
        try {
            await API.categories.delete(id);
            Toast.show('Category deleted', 'success');
            this.loadCategoriesTable();
            this.loadStats();
        } catch (error) {
            Toast.show(error.message, 'error');
        }
    },

    async deleteProduct(id) {
        if (!confirm('Delete this product?')) return;
        try {
            await API.products.delete(id);
            Toast.show('Product deleted', 'success');
            this.loadProductsTable();
            this.loadStats();
        } catch (error) {
            Toast.show(error.message, 'error');
        }
    },

    async deleteCartItem(id) {
        if (!confirm('Delete this cart item?')) return;
        try {
            await API.cart.delete(id);
            Toast.show('Cart item deleted', 'success');
            this.loadCartTable();
        } catch (error) {
            Toast.show(error.message, 'error');
        }
    },

    async deleteOrder(id) {
        if (!confirm('Delete this order?')) return;
        try {
            await API.orders.delete(id);
            Toast.show('Order deleted', 'success');
            this.loadOrdersTable();
            this.loadStats();
        } catch (error) {
            Toast.show(error.message, 'error');
        }
    },

    // ── Helper: Dynamic Form Modal ──────────────────────────────────────

    _showFormModal(title, formHTML, onSubmit) {
        const existing = document.getElementById('dynamic-modal');
        if (existing) existing.remove();

        const modalHTML = `
            <div class="modal-overlay active" id="dynamic-modal" onclick="if(event.target===this)Modal.hide('dynamic-modal')">
                <div class="modal">
                    <div class="modal-header">
                        <h2>${title}</h2>
                        <button class="modal-close" onclick="Modal.hide('dynamic-modal')">✕</button>
                    </div>
                    ${formHTML}
                    <button class="btn btn-primary btn-lg" style="width:100%; margin-top: var(--space-lg);" id="modal-submit-btn">${title}</button>
                </div>
            </div>
        `;

        document.body.insertAdjacentHTML('beforeend', modalHTML);
        document.body.style.overflow = 'hidden';

        document.getElementById('modal-submit-btn').addEventListener('click', async () => {
            try {
                await onSubmit();
            } catch (error) {
                Toast.show(error.message, 'error');
            }
        });
    }
};


// ═══════════════════════════════════════════════════════════════════════════════
// REGISTRATION MODULE
// ═══════════════════════════════════════════════════════════════════════════════
const RegisterPage = {
    async register(event) {
        event.preventDefault();

        const data = {
            full_name: document.getElementById('reg-name').value.trim(),
            email: document.getElementById('reg-email').value.trim(),
            phone: document.getElementById('reg-phone').value.trim(),
            address: document.getElementById('reg-address').value.trim(),
            password: document.getElementById('reg-password').value,
        };

        // Validation
        if (!data.full_name || !data.email || !data.phone || !data.address || !data.password) {
            Toast.show('Please fill in all fields', 'warning');
            return;
        }

        if (!data.email.includes('@')) {
            Toast.show('Please enter a valid email', 'warning');
            return;
        }

        try {
            const result = await API.customers.add(data);
            Toast.show('Registration successful! Please login.', 'success');
            setTimeout(() => {
                window.location.href = 'login.html';
            }, 1500);
        } catch (error) {
            Toast.show(error.message, 'error');
        }
    }
};


// ═══════════════════════════════════════════════════════════════════════════════
// LOGIN MODULE
// ═══════════════════════════════════════════════════════════════════════════════
const LoginPage = {
    async login(event) {
        event.preventDefault();

        const data = {
            email: document.getElementById('login-email').value.trim(),
            password: document.getElementById('login-password').value,
        };

        if (!data.email || !data.password) {
            Toast.show('Please enter email and password', 'warning');
            return;
        }

        try {
            const result = await API.customers.login(data);
            Auth.setUser(result.customer);
            Toast.show(`Welcome back, ${result.customer.full_name}! 🎉`, 'success');
            setTimeout(() => {
                window.location.href = 'index.html';
            }, 1000);
        } catch (error) {
            Toast.show(error.message, 'error');
        }
    }
};


// ═══════════════════════════════════════════════════════════════════════════════
// INITIALIZATION
// ═══════════════════════════════════════════════════════════════════════════════
document.addEventListener('DOMContentLoaded', () => {
    Toast.init();
    Nav.init();
});
