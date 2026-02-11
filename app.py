import streamlit as st
import json
import os
import random
import string
from datetime import datetime
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="JJ Chemicals - Customer Portal",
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

def save_inventory(inventory):
    """Save inventory back to file"""
    save_json_file('productquantity.json', {'inventory': inventory})

# ==================== AUTHENTICATION ====================

def generate_otp():
    """Generate 4-digit OTP"""
    return ''.join(random.choices(string.digits, k=4))

def authenticate_user():
    """Handle authentication flow"""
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
        st.markdown("## 🔐 Customer Login Portal")
        
        # Step 1: Enter Mobile or Email
        if 'auth_step' not in st.session_state:
            st.session_state.auth_step = 'identifier'
        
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
    
    if 'cart' not in st.session_state:
        st.session_state.cart = []
    
    if not st.session_state.logged_in:
        authenticate_user()
    else:
        # Main application
        show_main_app()

def show_main_app():
    """Display main application after login"""
    
    # Header
    st.markdown(f"""
        <div class="header-container">
            <div class="company-name">🧪 JJ CHEMICALS</div>
            <div class="company-info">
                📍 Haji Pura, Sialkot | 📞 03216100480<br>
                Welcome, <strong>{st.session_state.user_name}</strong> | 
                <small style="cursor: pointer;" onclick="location.reload()">Logout</small>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("## 📋 Menu")
        page = st.radio("Select Page", ["🛒 Order", "📦 Cart", "💳 Checkout", "📄 My Orders"])
        
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.cart = []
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
