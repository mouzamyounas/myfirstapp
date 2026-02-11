import streamlit as st
import json
import os
import random
import string
from datetime import datetime
import pandas as pd
from io import BytesIO
import csv

# Page Configuration
st.set_page_config(
    page_title="JJ Chemicals - Portal",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Chemical Business Theme
st.markdown("""
    <style>
    :root {
        --primary-color: #1e3a8a;
        --secondary-color: #fbbf24;
        --danger-color: #dc2626;
        --success-color: #059669;
        --warning-color: #f59e0b;
        --light-bg: #f3f4f6;
        --dark-text: #1f2937;
    }
    
    .main {
        background-color: #f9fafb;
    }
    
    .header-container {
        background: linear-gradient(135deg, #1e3a8a 0%, #2563eb 100%);
        padding: 30px;
        border-radius: 10px;
        margin-bottom: 30px;
        color: white;
    }
    
    .company-name {
        font-size: 3em;
        font-weight: bold;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .company-info {
        font-size: 1em;
        margin-top: 10px;
        opacity: 0.95;
    }
    
    .safety-badge {
        background-color: #dc2626;
        color: white;
        padding: 10px 15px;
        border-radius: 5px;
        display: inline-block;
        margin: 5px;
        font-weight: bold;
    }
    
    .product-card {
        background: white;
        border: 2px solid #e5e7eb;
        border-radius: 8px;
        padding: 15px;
        margin: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    .product-card:hover {
        border-color: #2563eb;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.2);
        transform: translateY(-2px);
    }
    
    .cart-item {
        background: white;
        border-left: 4px solid #2563eb;
        padding: 12px;
        margin: 8px 0;
        border-radius: 4px;
    }
    
    .invoice-header {
        text-align: center;
        border-bottom: 3px solid #1e3a8a;
        padding-bottom: 20px;
        margin-bottom: 20px;
    }
    
    .invoice-content {
        font-family: 'Courier New', monospace;
        background: white;
        padding: 20px;
        border-radius: 5px;
    }
    
    .successful-status {
        background-color: #d1fae5;
        border-left: 4px solid #059669;
        padding: 15px;
        border-radius: 5px;
        color: #065f46;
    }
    
    .warning-status {
        background-color: #fef3c7;
        border-left: 4px solid #f59e0b;
        padding: 15px;
        border-radius: 5px;
        color: #78350f;
    }
    
    .danger-status {
        background-color: #fee2e2;
        border-left: 4px solid #dc2626;
        padding: 15px;
        border-radius: 5px;
        color: #7f1d1d;
    }
    </style>
""", unsafe_allow_html=True)

# ==================== DATA MANAGEMENT ====================

def load_json_file(filename):
    """Load JSON file"""
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_json_file(filename, data):
    """Save JSON file"""
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)

def load_prices():
    """Load product prices"""
    return load_json_file('prices.json').get('products', [])

def load_inventory():
    """Load product inventory"""
    return load_json_file('productquantity.json').get('inventory', [])

def load_salespersons():
    """Load salespersons list"""
    return load_json_file('salesperson.json').get('salespersons', [])

def load_users():
    """Load users database"""
    return load_json_file('users.json').get('users', [])

def save_users(users):
    """Save users to database"""
    save_json_file('users.json', {'users': users})

def load_admins():
    """Load admin database"""
    return load_json_file('admins.json').get('admins', [])

def save_admins(admins):
    """Save admins to database"""
    save_json_file('admins.json', {'admins': admins})

def save_inventory(inventory):
    """Save inventory back to file"""
    save_json_file('productquantity.json', {'inventory': inventory})

# ==================== AUTHENTICATION ====================

def generate_otp():
    """Generate 4-digit OTP"""
    return ''.join(random.choices(string.digits, k=4))

def authenticate_user():
    """Handle authentication flow for both admin and customer"""
    st.markdown("""
        <div class="header-container">
            <div class="company-name">🧪 JJ CHEMICALS</div>
            <div class="company-info">
                📍 Haji Pura, Sialkot | 📞 03216100480<br>
                <div class="safety-badge">⚠️ SAFETY FIRST</div>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        # Tab selection: Login Type
        login_type = st.radio("Select Login Type", ["👤 Customer", "👨‍💼 Admin"], horizontal=True)
        
        st.markdown("---")
        
        if login_type == "👤 Customer":
            authenticate_customer()
        else:
            authenticate_admin()

def authenticate_admin():
    """Admin authentication"""
    st.markdown("## 👨‍💼 Admin Login")
    
    col1, col2, col3 = st.columns([1, 1.5, 1])
    
    with col2:
        admin_id = st.text_input("Admin ID", placeholder="e.g., 03216100480")
        password = st.text_input("Password", type="password", placeholder="Enter admin password")
        
        if st.button("🔓 Admin Login", use_container_width=True):
            admins = load_admins()
            admin = next((a for a in admins if a['id'] == admin_id and a['password'] == password), None)
            
            if admin and admin['status'] == 'active':
                st.session_state.logged_in = True
                st.session_state.user_type = 'admin'
                st.session_state.admin_name = admin['name']
                st.session_state.admin_id = admin['id']
                st.success(f"✅ Welcome Admin: {admin['name']}")
                st.rerun()
            else:
                st.error("❌ Invalid Admin credentials or account inactive")
        
        st.info("Demo Admin\nID: 03216100480\nPassword: abidali")

def authenticate_customer():
    """Customer authentication"""
    st.markdown("## 🔐 Customer Login Portal")
    
    # Step 1: Enter Mobile or Email
    if 'auth_step' not in st.session_state:
        st.session_state.auth_step = 'identifier'
    
    col1, col2, col3 = st.columns([1, 1.5, 1])
    
    with col2:
        if st.session_state.auth_step == 'identifier':
            st.info("📱 Enter your Mobile Number or Email to continue")
            identifier = st.text_input(
                "Mobile Number or Email",
                placeholder="e.g., 03001234567 or email@example.com"
            )
            
            if st.button("📤 Send OTP", use_container_width=True):
                if identifier:
                    st.session_state.identifier = identifier
                    st.session_state.otp_generated = generate_otp()
                    st.session_state.auth_step = 'otp'
                    st.rerun()
                else:
                    st.error("Please enter a mobile number or email")
        
        # Step 2: Verify OTP
        elif st.session_state.auth_step == 'otp':
            st.success(f"✅ OTP sent to {st.session_state.identifier}")
            st.warning(f"Demo OTP: {st.session_state.otp_generated}")
            
            otp_input = st.text_input(
                "Enter 4-digit OTP",
                placeholder="1234",
                max_chars=4
            )
            
            col_verify, col_resend = st.columns(2)
            with col_verify:
                if st.button("✓ Verify OTP", use_container_width=True):
                    if otp_input == st.session_state.otp_generated:
                        st.session_state.auth_step = 'login'
                        st.rerun()
                    else:
                        st.error("❌ Invalid OTP. Please try again.")
            
            with col_resend:
                if st.button("🔄 Resend OTP", use_container_width=True):
                    st.session_state.otp_generated = generate_otp()
                    st.warning(f"New OTP: {st.session_state.otp_generated}")
        
        # Step 3: Login/Register
        elif st.session_state.auth_step == 'login':
            users = load_users()
            user_exists = any(u['identifier'] == st.session_state.identifier for u in users)
            
            st.info(f"✅ OTP Verified for {st.session_state.identifier}")
            
            if user_exists:
                st.markdown("### 🔓 Login")
                user_data = next((u for u in users if u['identifier'] == st.session_state.identifier), None)
                
                password = st.text_input("Password", type="password")
                
                if st.button("🔓 Login", use_container_width=True):
                    if password == user_data['password']:
                        st.session_state.logged_in = True
                        st.session_state.user_type = 'customer'
                        st.session_state.user_name = user_data['name']
                        st.session_state.user_data = user_data
                        st.success(f"✅ Welcome back, {user_data['name']}!")
                        st.rerun()
                    else:
                        st.error("❌ Incorrect password")
            else:
                st.markdown("### 📝 Register New Account")
                name = st.text_input("Full Name", placeholder="Enter your name")
                password = st.text_input("Create Password", type="password", placeholder="Enter password")
                password_confirm = st.text_input("Confirm Password", type="password", placeholder="Confirm password")
                
                if st.button("✅ Register", use_container_width=True):
                    if not name:
                        st.error("Please enter your name")
                    elif not password or not password_confirm:
                        st.error("Please enter password")
                    elif password != password_confirm:
                        st.error("Passwords don't match")
                    elif len(password) < 4:
                        st.error("Password must be at least 4 characters")
                    else:
                        # Register new user
                        new_user = {
                            'identifier': st.session_state.identifier,
                            'name': name,
                            'password': password,
                            'email': st.session_state.identifier if '@' in st.session_state.identifier else '',
                            'deliveryAddress': ''
                        }
                        users.append(new_user)
                        save_users(users)
                        
                        st.session_state.logged_in = True
                        st.session_state.user_type = 'customer'
                        st.session_state.user_name = name
                        st.session_state.user_data = new_user
                        st.success("✅ Account created successfully!")
                        st.rerun()

# ==================== CART MANAGEMENT ====================

def initialize_cart():
    """Initialize shopping cart"""
    if 'cart' not in st.session_state:
        st.session_state.cart = []

def add_to_cart(product_id, product_name, weight_grams, price_per_kg):
    """Add item to cart"""
    initialize_cart()
    
    # Check if product already in cart
    existing_item = next((item for item in st.session_state.cart if item['product_id'] == product_id), None)
    
    price = (weight_grams / 1000) * price_per_kg
    
    if existing_item:
        existing_item['weight'] += weight_grams
        existing_item['subtotal'] = (existing_item['weight'] / 1000) * price_per_kg
    else:
        st.session_state.cart.append({
            'product_id': product_id,
            'product_name': product_name,
            'weight': weight_grams,
            'unit': 'KG' if weight_grams >= 1000 else 'Grams',
            'price_per_kg': price_per_kg,
            'subtotal': price
        })

def remove_from_cart(product_id):
    """Remove item from cart"""
    st.session_state.cart = [item for item in st.session_state.cart if item['product_id'] != product_id]

def calculate_total():
    """Calculate cart total"""
    initialize_cart()
    return sum(item['subtotal'] for item in st.session_state.cart)

# ==================== MAIN APP ====================

def main():
    # Initialize session state
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    
    if 'user_type' not in st.session_state:
        st.session_state.user_type = None
    
    if 'cart' not in st.session_state:
        st.session_state.cart = []
    
    if not st.session_state.logged_in:
        authenticate_user()
    else:
        # Route based on user type
        if st.session_state.user_type == 'admin':
            show_admin_dashboard()
        else:
            show_customer_app()

def show_customer_app():
    """Display customer application after login"""
    
    # Header
    st.markdown(f"""
        <div class="header-container">
            <div class="company-name">🧪 JJ CHEMICALS</div>
            <div class="company-info">
                📍 Haji Pura, Sialkot | 📞 03216100480<br>
                Welcome, <strong>{st.session_state.user_name}</strong> | 
                <small style="cursor: pointer;">Logout</small>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("## 📋 Menu")
        page = st.radio("Select Page", ["🛒 Order", "📦 Cart", "💳 Checkout", "📄 My Orders"])
        
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user_type = None
            st.session_state.cart = []
            st.session_state.auth_step = 'identifier'
            st.rerun()
    
    # Page routing
    if page == "🛒 Order":
        show_order_page()
    elif page == "📦 Cart":
        show_cart_page()
    elif page == "💳 Checkout":
        show_checkout_page()
    elif page == "📄 My Orders":
        show_orders_page()

def show_admin_dashboard():
    """Display admin dashboard"""
    
    # Header
    st.markdown(f"""
        <div class="header-container" style="background: linear-gradient(135deg, #7c3aed 0%, #d946ef 100%);">
            <div class="company-name">👨‍💼 ADMIN DASHBOARD</div>
            <div class="company-info">
                🧪 JJ CHEMICALS<br>
                Admin: <strong>{st.session_state.admin_name}</strong> (ID: {st.session_state.admin_id})
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("## 🎛️ Admin Menu")
        admin_page = st.radio(
            "Select Option",
            [
                "📊 Dashboard",
                "👥 Create Admin ID",
                "📦 Product Management",
                "💰 Pricing",
                "📦 Inventory",
                "📄 Order Reports",
                "🛒 Customer Orders"
            ]
        )
        
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user_type = None
            st.session_state.auth_step = 'identifier'
            st.rerun()
    
    # Page routing
    if admin_page == "📊 Dashboard":
        show_admin_dashboard_page()
    elif admin_page == "👥 Create Admin ID":
        create_admin_id_page()
    elif admin_page == "📦 Product Management":
        manage_products_page()
    elif admin_page == "💰 Pricing":
        manage_pricing_page()
    elif admin_page == "📦 Inventory":
        manage_inventory_page()
    elif admin_page == "📄 Order Reports":
        order_reports_page()
    elif admin_page == "🛒 Customer Orders":
        admin_customer_orders_page()

# ==================== ADMIN FUNCTIONS ====================

def show_admin_dashboard_page():
    """Admin dashboard overview"""
    st.markdown("## 📊 Dashboard Overview")
    
    prices = load_prices()
    inventory = load_inventory()
    users = load_users()
    admins = load_admins()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Products", len(prices))
    
    with col2:
        st.metric("Total Admins", len(admins))
    
    with col3:
        st.metric("Total Customers", len(users))
    
    with col4:
        total_inventory = sum(inv['quantity'] for inv in inventory)
        st.metric("Total Stock (KG)", f"{total_inventory:.1f}")
    
    st.markdown("---")
    st.markdown("### 📦 Inventory Status")
    
    inventory_df = pd.DataFrame([{'Product': inv['name'], 'Quantity (KG)': inv['quantity']} for inv in inventory])
    st.dataframe(inventory_df, use_container_width=True)

def create_admin_id_page():
    """Create new admin ID page"""
    st.markdown("## 👥 Create New Admin ID")
    
    col1, col2 = st.columns(2)
    
    with col1:
        new_admin_id = st.text_input("Admin ID", placeholder="e.g., 03001234567")
    
    with col2:
        new_admin_name = st.text_input("Admin Name", placeholder="Enter name")
    
    col3, col4 = st.columns(2)
    
    with col3:
        new_admin_password = st.text_input("Password", type="password", placeholder="Enter password")
    
    with col4:
        confirm_password = st.text_input("Confirm Password", type="password", placeholder="Confirm password")
    
    if st.button("✅ Create Admin ID", use_container_width=True, type="primary"):
        if not new_admin_id or not new_admin_name or not new_admin_password:
            st.error("All fields are required")
        elif new_admin_password != confirm_password:
            st.error("Passwords don't match")
        elif len(new_admin_password) < 4:
            st.error("Password must be at least 4 characters")
        else:
            admins = load_admins()
            
            # Check if admin ID already exists
            if any(a['id'] == new_admin_id for a in admins):
                st.error("Admin ID already exists")
            else:
                new_admin = {
                    'id': new_admin_id,
                    'password': new_admin_password,
                    'name': new_admin_name,
                    'createdDate': datetime.now().strftime('%Y-%m-%d'),
                    'status': 'active'
                }
                admins.append(new_admin)
                save_admins(admins)
                
                st.success(f"✅ Admin ID created successfully!")
                st.markdown(f"""
                    **Admin Details:**
                    - ID: {new_admin_id}
                    - Name: {new_admin_name}
                    - Created: {datetime.now().strftime('%Y-%m-%d')}
                """)

def manage_products_page():
    """Manage products"""
    st.markdown("## 📦 Product Management")
    
    prices = load_prices()
    
    st.markdown("### 📋 Current Products")
    
    products_df = pd.DataFrame(prices)
    st.dataframe(products_df, use_container_width=True)
    
    st.markdown("### ➕ Add New Product")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        product_name = st.text_input("Product Name")
    
    with col2:
        product_category = st.text_input("Category")
    
    with col3:
        product_price = st.number_input("Price per KG (PKR)", min_value=0, step=100)
    
    if st.button("➕ Add Product", use_container_width=True, type="primary"):
        if not product_name or not product_category:
            st.error("Product name and category are required")
        elif product_price <= 0:
            st.error("Price must be greater than 0")
        else:
            new_id = max([p['id'] for p in prices], default=0) + 1
            new_product = {
                'id': new_id,
                'name': product_name,
                'pricePerKg': product_price,
                'category': product_category
            }
            prices.append(new_product)
            save_json_file('prices.json', {'products': prices})
            
            # Also add to inventory
            inventory = load_inventory()
            inventory.append({'id': new_id, 'name': product_name, 'quantity': 0})
            save_inventory(inventory)
            
            st.success(f"✅ Product '{product_name}' added successfully!")
            st.rerun()

def manage_pricing_page():
    """Manage product prices"""
    st.markdown("## 💰 Price Management")
    
    prices = load_prices()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📋 Current Prices")
        for product in prices:
            st.markdown(f"**{product['name']}**: PKR {product['pricePerKg']}/KG")
    
    with col2:
        st.markdown("### ✏️ Update Price")
        
        product_options = {p['name']: p['id'] for p in prices}
        selected_product_name = st.selectbox("Select Product", list(product_options.keys()))
        selected_product_id = product_options[selected_product_name]
        
        current_product = next((p for p in prices if p['id'] == selected_product_id), None)
        current_price = current_product['pricePerKg'] if current_product else 0
        
        new_price = st.number_input(
            f"New Price for {selected_product_name}",
            min_value=0,
            value=current_price,
            step=100
        )
        
        if st.button("💾 Update Price", use_container_width=True, type="primary"):
            if new_price > 0:
                for product in prices:
                    if product['id'] == selected_product_id:
                        product['pricePerKg'] = new_price
                
                save_json_file('prices.json', {'products': prices})
                st.success(f"✅ Price updated for '{selected_product_name}'!")
                st.rerun()
            else:
                st.error("Price must be greater than 0")

def manage_inventory_page():
    """Manage inventory"""
    st.markdown("## 📦 Inventory Management")
    
    inventory = load_inventory()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📊 Current Stock")
        
        inventory_df = pd.DataFrame(inventory)
        st.dataframe(inventory_df, use_container_width=True)
    
    with col2:
        st.markdown("### ➕ Update Stock")
        
        product_options = {inv['name']: inv['id'] for inv in inventory}
        selected_product_name = st.selectbox("Select Product", list(product_options.keys()))
        selected_product_id = product_options[selected_product_name]
        
        current_inv = next((inv for inv in inventory if inv['id'] == selected_product_id), None)
        current_qty = current_inv['quantity'] if current_inv else 0
        
        action = st.radio("Action", ["Add Stock", "Set Quantity"])
        
        qty = st.number_input(
            "Quantity (KG)",
            min_value=0,
            step=10
        )
        
        if st.button("💾 Update Stock", use_container_width=True, type="primary"):
            for inv in inventory:
                if inv['id'] == selected_product_id:
                    if action == "Add Stock":
                        inv['quantity'] += qty
                    else:
                        inv['quantity'] = qty
            
            save_inventory(inventory)
            st.success(f"✅ Stock updated for '{selected_product_name}'!")
            st.rerun()

def order_reports_page():
    """Daily order reports"""
    st.markdown("## 📄 Order Reports")
    
    if 'orders' not in st.session_state or not st.session_state.orders:
        st.info("No orders have been placed yet")
        return
    
    orders = st.session_state.orders
    
    st.markdown(f"### 📊 Total Orders: {len(orders)}")
    
    total_amount = sum(order['total'] for order in orders)
    st.metric("Total Revenue", f"PKR {total_amount:.2f}")
    
    st.markdown("---")
    st.markdown("### 📋 Order Details")
    
    # Create detailed report
    report_data = []
    for order in orders:
        report_data.append({
            'Order ID': order['order_id'],
            'Customer': order['customer'],
            'Date': order['date'],
            'Total Items': len(order['items']),
            'Total Amount': f"PKR {order['total']:.2f}",
            'Salesperson': order['salesperson'],
            'Delivery': order['delivery_option'],
            'Payment': order['payment_method']
        })
    
    report_df = pd.DataFrame(report_data)
    st.dataframe(report_df, use_container_width=True)
    
    # Download CSV
    csv_buffer = BytesIO()
    report_df.to_csv(csv_buffer, index=False)
    csv_buffer.seek(0)
    
    st.download_button(
        label="📥 Download Report as CSV",
        data=csv_buffer.getvalue(),
        file_name=f"order_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime="text/csv"
    )

def admin_customer_orders_page():
    """Admin can place customer orders"""
    st.markdown("## 🛒 Place Customer Order (Admin Access)")
    
    st.info("As admin, you can place orders for customers")
    
    # Select customer
    users = load_users()
    customer_options = [f"{u['name']} ({u['identifier']})" for u in users]
    
    if customer_options:
        selected_customer_str = st.selectbox("Select Customer", customer_options)
        customer_name = selected_customer_str.split(' (')[0]
        customer = next((u for u in users if u['name'] == customer_name), None)
    else:
        st.warning("No customers available. Register customers first.")
        customer = None
    
    if customer:
        # Initialize temp cart
        if 'admin_order_cart' not in st.session_state:
            st.session_state.admin_order_cart = []
        
        # Product selection
        st.markdown("### 📦 Add Products to Order")
        
        prices = load_prices()
        inventory = load_inventory()
        
        cols = st.columns(2)
        
        for idx, product in enumerate(prices):
            stock = next((inv['quantity'] for inv in inventory if inv['id'] == product['id']), 0)
            status = "✅ Available" if stock > 0 else "❌ Out of Stock"
            
            with cols[idx % 2]:
                st.markdown(f"""
                    <div class="product-card">
                        <h4>{product['name']}</h4>
                        <p><strong>Price:</strong> PKR {product['pricePerKg']}/KG</p>
                        <p><strong>Stock:</strong> {stock} KG {status}</p>
                    </div>
                """, unsafe_allow_html=True)
                
                if stock > 0:
                    weight = st.number_input(
                        f"Weight (KG) - {product['name']}",
                        min_value=0.0,
                        step=0.1,
                        key=f"admin_weight_{product['id']}"
                    )
                    
                    if st.button(f"Add to Order", key=f"admin_add_{product['id']}", use_container_width=True):
                        if weight > 0:
                            weight_grams = weight * 1000
                            price = (weight_grams / 1000) * product['pricePerKg']
                            
                            existing = next((item for item in st.session_state.admin_order_cart if item['product_id'] == product['id']), None)
                            if existing:
                                existing['weight'] += weight_grams
                                existing['subtotal'] = (existing['weight'] / 1000) * product['pricePerKg']
                            else:
                                st.session_state.admin_order_cart.append({
                                    'product_id': product['id'],
                                    'product_name': product['name'],
                                    'weight': weight_grams,
                                    'price_per_kg': product['pricePerKg'],
                                    'subtotal': price
                                })
                            st.success(f"Added to order!")

def show_order_page():
    """Display order management page"""
    st.markdown("## 🛒 Place Your Order")
    
    prices = load_prices()
    inventory = load_inventory()
    
    if not prices:
        st.error("No products available")
        return
    
    # Create product cards
    cols = st.columns(2)
    
    for idx, product in enumerate(prices):
        # Get stock quantity
        stock = next((inv['quantity'] for inv in inventory if inv['id'] == product['id']), 0)
        status = "✅ Available" if stock > 0 else "❌ Out of Stock"
        
        with cols[idx % 2]:
            st.markdown(f"""
                <div class="product-card">
                    <h4>{product['name']}</h4>
                    <p><strong>Category:</strong> {product['category']}</p>
                    <p><strong>Price:</strong> PKR {product['pricePerKg']}/KG</p>
                    <p><strong>Stock:</strong> {stock} KG {status}</p>
                </div>
            """, unsafe_allow_html=True)
            
            if stock > 0:
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    unit = st.radio("Unit", ["KG", "Grams"], key=f"unit_{product['id']}", horizontal=True)
                
                with col2:
                    if unit == "KG":
                        weight = st.number_input("Weight (KG)", min_value=0.1, step=0.1, key=f"kg_{product['id']}")
                        weight_grams = weight * 1000
                    else:
                        weight = st.number_input("Weight (Grams)", min_value=100, step=100, key=f"grams_{product['id']}")
                        weight_grams = weight
                
                if st.button(f"➕ Add to Cart", key=f"add_{product['id']}", use_container_width=True):
                    add_to_cart(product['id'], product['name'], weight_grams, product['pricePerKg'])
                    st.success(f"✅ Added {product['name']} to cart!")
            else:
                st.markdown('<div class="danger-status">This product is currently unavailable</div>', unsafe_allow_html=True)

def show_cart_page():
    """Display shopping cart"""
    st.markdown("## 📦 Shopping Cart")
    
    if not st.session_state.cart:
        st.info("Your cart is empty. Start shopping!")
        return
    
    st.markdown("### 📋 Cart Items")
    
    # Cart table
    cart_data = []
    for item in st.session_state.cart:
        cart_data.append({
            'Product': item['product_name'],
            'Weight': f"{item['weight']} g",
            'Unit': item['unit'],
            'Price (KG)': f"PKR {item['price_per_kg']}",
            'Subtotal': f"PKR {item['subtotal']:.2f}"
        })
    
    df = pd.DataFrame(cart_data)
    st.dataframe(df, use_container_width=True)
    
    # Cart items with remove button
    for idx, item in enumerate(st.session_state.cart):
        col1, col2, col3 = st.columns([3, 1, 1])
        
        with col1:
            st.markdown(f"""
                <div class="cart-item">
                    <strong>{item['product_name']}</strong><br>
                    {item['weight']}g | PKR {item['subtotal']:.2f}
                </div>
            """, unsafe_allow_html=True)
        
        with col3:
            if st.button("🗑️", key=f"remove_{idx}", help="Remove from cart"):
                remove_from_cart(item['product_id'])
                st.rerun()
    
    # Total
    total = calculate_total()
    st.markdown(f"""
        <div style="background: #1e3a8a; color: white; padding: 20px; border-radius: 8px; margin-top: 20px;">
            <h3 style="margin: 0; text-align: right;">Cart Total: PKR {total:.2f}</h3>
        </div>
    """, unsafe_allow_html=True)

def show_checkout_page():
    """Display checkout page"""
    st.markdown("## 💳 Checkout")
    
    if not st.session_state.cart:
        st.error("Your cart is empty!")
        return
    
    st.markdown("### 1️⃣ Delivery Details")
    
    col1, col2 = st.columns(2)
    
    with col1:
        delivery_option = st.radio("Delivery Option", ["🏪 Pick-up", "🚚 Office Delivery"])
    
    with col2:
        delivery_address = st.text_area(
            "Delivery Address",
            value=st.session_state.user_data.get('deliveryAddress', ''),
            height=100
        )
    
    st.markdown("### 2️⃣ Salesperson Selection")
    
    salespersons = load_salespersons()
    salesperson_names = [sp['name'] for sp in salespersons]
    selected_salesperson = st.selectbox("Select Salesperson", salesperson_names)
    
    st.markdown("### 3️⃣ Payment Method")
    
    payment_method = st.radio(
        "Select Payment Method",
        [
            "💵 Cash on Delivery",
            "💰 Cash on Pick-up",
            "✅ Check",
            "🏦 Online Transfer",
            "📝 Others"
        ]
    )
    
    st.markdown("### 📋 Order Summary")
    
    # Display cart items
    for item in st.session_state.cart:
        st.markdown(f"""
            <div class="cart-item">
                <strong>{item['product_name']}</strong><br>
                {item['weight']}g | PKR {item['subtotal']:.2f}
            </div>
        """, unsafe_allow_html=True)
    
    total = calculate_total()
    st.markdown(f"""
        <div style="background: #059669; color: white; padding: 20px; border-radius: 8px; margin: 20px 0;">
            <h3 style="margin: 0; text-align: right;">Total Bill: PKR {total:.2f}</h3>
        </div>
    """, unsafe_allow_html=True)
    
    # Complete Order Button
    if st.button("✅ Complete Order & Generate Invoice", use_container_width=True, type="primary"):
        # Update user delivery address
        users = load_users()
        for user in users:
            if user['identifier'] == st.session_state.user_data['identifier']:
                user['deliveryAddress'] = delivery_address
        save_users(users)
        
        # Update inventory
        inventory = load_inventory()
        for item in st.session_state.cart:
            for inv in inventory:
                if inv['id'] == item['product_id']:
                    inv['quantity'] -= (item['weight'] / 1000)
        save_inventory(inventory)
        
        # Store order
        order = {
            'order_id': f"JJC-{datetime.now().strftime('%Y%m%d%H%M%S')}",
            'customer': st.session_state.user_name,
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'items': st.session_state.cart,
            'delivery_option': delivery_option,
            'delivery_address': delivery_address,
            'salesperson': selected_salesperson,
            'payment_method': payment_method,
            'total': total
        }
        
        if 'orders' not in st.session_state:
            st.session_state.orders = []
        st.session_state.orders.append(order)
        
        # Show invoice
        st.session_state.show_invoice = True
        st.session_state.current_order = order
        st.session_state.cart = []
        st.rerun()
    
    # Display invoice if exists
    if st.session_state.get('show_invoice', False):
        show_invoice(st.session_state.current_order)

def show_invoice(order):
    """Generate and display invoice"""
    st.markdown("---")
    st.markdown("### 📄 Invoice Generated")
    
    invoice_html = f"""
    <div class="invoice-content">
        <div class="invoice-header">
            <h1 style="color: #1e3a8a; margin: 0;">JJ CHEMICALS</h1>
            <p style="margin: 5px 0; color: #666;">📍 Haji Pura, Sialkot</p>
            <p style="margin: 5px 0; color: #666;">📞 Phone: 03216100480</p>
        </div>
        
        <table style="width: 100%; margin: 20px 0;">
            <tr>
                <td><strong>Invoice No:</strong> {order['order_id']}</td>
                <td style="text-align: right;"><strong>Date:</strong> {order['date']}</td>
            </tr>
            <tr>
                <td><strong>Buyer Name:</strong> {order['customer']}</td>
                <td style="text-align: right;"><strong>Salesperson:</strong> {order['salesperson']}</td>
            </tr>
            <tr>
                <td colspan="2"><strong>Delivery Mode:</strong> {order['delivery_option']}</td>
            </tr>
            <tr>
                <td colspan="2"><strong>Address:</strong> {order['delivery_address']}</td>
            </tr>
        </table>
        
        <table style="width: 100%; border-collapse: collapse; margin: 20px 0;">
            <tr style="background-color: #1e3a8a; color: white;">
                <th style="border: 1px solid #ddd; padding: 8px; text-align: left;">Product Name</th>
                <th style="border: 1px solid #ddd; padding: 8px; text-align: center;">Qty (KG)</th>
                <th style="border: 1px solid #ddd; padding: 8px; text-align: right;">Price (Per KG)</th>
                <th style="border: 1px solid #ddd; padding: 8px; text-align: right;">Subtotal (PKR)</th>
            </tr>
    """
    
    total_items = 0
    for item in order['items']:
        qty_kg = item['weight'] / 1000
        invoice_html += f"""
            <tr>
                <td style="border: 1px solid #ddd; padding: 8px;">{item['product_name']}</td>
                <td style="border: 1px solid #ddd; padding: 8px; text-align: center;">{qty_kg:.2f}</td>
                <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">PKR {item['price_per_kg']}</td>
                <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">PKR {item['subtotal']:.2f}</td>
            </tr>
        """
        total_items += 1
    
    invoice_html += f"""
            <tr style="background-color: #f3f4f6; font-weight: bold;">
                <td style="border: 1px solid #ddd; padding: 8px;" colspan="3">Total Items: {total_items}</td>
                <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">PKR {order['total']:.2f}</td>
            </tr>
        </table>
        
        <div style="margin-top: 20px; background-color: #e0f2fe; padding: 15px; border-radius: 5px;">
            <strong>Payment Method:</strong> {order['payment_method']}<br>
            <strong>Status:</strong> Order Confirmed ✅<br>
            <strong>Thank You!</strong> Your order will be processed shortly.
        </div>
    </div>
    """
    
    st.markdown(invoice_html, unsafe_allow_html=True)
    
    # Download invoice button
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("🖨️ Print Invoice", use_container_width=True):
            st.info("Invoice printed successfully!")
    
    with col2:
        if st.button("📋 Continue Shopping", use_container_width=True):
            st.session_state.show_invoice = False
            st.rerun()

def show_orders_page():
    """Display customer orders history"""
    st.markdown("## 📄 My Orders")
    
    if 'orders' not in st.session_state or not st.session_state.orders:
        st.info("You have no orders yet. Start shopping!")
        return
    
    for order in st.session_state.orders:
        with st.expander(f"Order {order['order_id']} - PKR {order['total']:.2f}"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown(f"""
                    **Date:** {order['date']}<br>
                    **Status:** ✅ Confirmed<br>
                    **Salesperson:** {order['salesperson']}
                """)
            
            with col2:
                st.markdown(f"""
                    **Delivery:** {order['delivery_option']}<br>
                    **Address:** {order['delivery_address']}<br>
                    **Payment:** {order['payment_method']}
                """)
            
            st.markdown("**Items Ordered:**")
            for item in order['items']:
                st.markdown(f"- {item['product_name']}: {item['weight']}g - PKR {item['subtotal']:.2f}")

if __name__ == "__main__":
    main()
