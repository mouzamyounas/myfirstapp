# JJ Chemicals - Customer Portal

A professional Streamlit web application for JJ Chemicals - a chemical distribution business based in Haji Pura, Sialkot.

## 🚀 Features

### Authentication
- **Mobile/Email Login**: Users can log in using mobile number or email
- **OTP Verification**: 4-digit OTP generation and verification
- **User Registration**: First-time users can create an account with name and password
- **Data Persistence**: User data stored in local `users.json` file

### Order Management
- **Product Catalog**: Browse 8+ chemical products with prices and inventory
- **Real-time Inventory**: Stock quantities updated from `productquantity.json`
- **Weight Calculation**: Order in KG or Grams with automatic price calculation
  - Formula: `Price = (WeightInGrams / 1000) × PricePerKG`
- **Live Cart**: Real-time shopping cart with running total
- **Stock Status**: Products marked as "Unavailable" when out of stock

### Checkout Process
- **Delivery Options**: Pick-up or Office Delivery
- **Delivery Address**: Save and edit delivery address
- **Salesperson Selection**: Choose from registered salespersons
- **Payment Methods**: 
  - Cash on Delivery
  - Cash on Pick-up
  - Check
  - Online Transfer
  - Others

### Invoice Generation
- **Professional Invoices**: Beautiful formatted invoices with:
  - Company name and contact details
  - Invoice number and date
  - Buyer information
  - Itemized product list
  - Total items and bill amount
  - Payment method and delivery details
- **Print Ready**: Formatted for printing
- **Order History**: Access all previous orders

## 📦 Installation

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Setup Instructions

1. **Clone or navigate to the project directory:**
```bash
cd test\ app
```

2. **Create a virtual environment (recommended):**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## 🏃 Running the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## 📁 File Structure

```
test app/
├── app.py                    # Main Streamlit application
├── prices.json              # Product prices and categories
├── productquantity.json     # Product inventory/stock
├── salesperson.json         # Salesperson information
├── users.json               # User accounts and profiles
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 💻 Data Files

### prices.json
Contains product information with prices per kilogram:
```json
{
  "products": [
    {
      "id": 1,
      "name": "Sodium Chloride (NaCl)",
      "pricePerKg": 850,
      "category": "Industrial Chemicals"
    }
  ]
}
```

### productquantity.json
Contains current inventory in kilograms:
```json
{
  "inventory": [
    {
      "id": 1,
      "name": "Sodium Chloride (NaCl)",
      "quantity": 500
    }
  ]
}
```

### salesperson.json
Contains registered salesperson names:
```json
{
  "salespersons": [
    {
      "id": 1,
      "name": "Ahmed Khan"
    }
  ]
}
```

### users.json
Stores user accounts (automatically created):
```json
{
  "users": [
    {
      "identifier": "03001234567",
      "name": "User Name",
      "password": "password123",
      "email": "email@example.com",
      "deliveryAddress": "Address details"
    }
  ]
}
```

## 🎨 Design Theme

The application uses a professional chemical business theme with:
- **Safety-focused colors**: Blue primary with safety red accents
- **Industrial aesthetic**: Professional gradient headers
- **Responsive layout**: Works on desktop and tablet devices
- **Safety badges**: Emphasizing workplace safety

## 🔐 Security Notes

**Demo Mode**: This application uses plain text passwords for demo purposes. For production:
- Implement proper password hashing (bcrypt, argon2)
- Use environment variables for sensitive data
- Add proper user session management
- Implement HTTPS/SSL

## 📝 Demo Credentials

Any username and password combination will work for testing.

Example:
- **Mobile**: 03001234567
- **Password**: demo123

## 🐛 Troubleshooting

**Issue**: "ModuleNotFoundError: No module named 'streamlit'"
- **Solution**: Run `pip install -r requirements.txt`

**Issue**: JSON file not found
- **Solution**: Ensure all JSON files are in the same directory as `app.py`

**Issue**: Port 8501 already in use
- **Solution**: Run `streamlit run app.py --server.port=8502`

## 📞 Contact

**JJ Chemicals**
- 📍 Haji Pura, Sialkot
- 📞 Phone: 03216100480

## 📄 License

This project is proprietary to JJ Chemicals.

## 👨‍💻 Developer Notes

Built with Streamlit for rapid web application development, this application provides a complete e-commerce solution for chemical product distribution. The modular design allows easy extension for:
- Admin dashboard
- Inventory management
- Advanced reporting
- Integration with payment gateways
- Multi-language support

---

**Version**: 1.0.0  
**Last Updated**: February 2026
