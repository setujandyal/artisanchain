# ArtisanChain - Python Desktop Application

A comprehensive multi-tenant SaaS platform for blockchain-based supply chain management in the handicraft industry, built with Python and Tkinter.

## 🚀 Features

### Multi-Tenant SaaS Architecture
- **Organization Management**: Create and manage multiple handicraft organizations
- **Role-Based Access Control**: Admin, Manager, Member, and Viewer roles
- **Data Isolation**: Each organization has its own secure data space
- **Custom Branding**: Organization-specific colors, logos, and domains

### Core Functionality
- **Product Management**: Register and track handicraft products
- **Blockchain Explorer**: View blocks, transactions, and product history
- **Verification System**: QR code-based product authentication
- **Supply Chain Tracking**: Complete journey visualization
- **User Management**: Invite and manage organization users

### Subscription Plans
- **FREE**: 5 users, 50 products
- **STARTER**: 15 users, 200 products ($29/month)
- **PROFESSIONAL**: 50 users, 1,000 products ($99/month)
- **ENTERPRISE**: Unlimited users and products ($499/month)

## 📋 Requirements

- Python 3.7+
- tkinter (usually included with Python)
- sqlite3 (usually included with Python)
- matplotlib
- qrcode
- pillow (PIL)

## 🛠️ Installation

1. Clone or download the project
2. Install required packages:
```bash
pip install matplotlib qrcode pillow
```

3. Run the application:
```bash
python main.py
```

## 🎯 Quick Start

### Login Credentials

The application comes with pre-configured demo accounts:

**Platform Admin:**
- Email: `admin@artisanchain.com`
- Password: `admin123`

**Organization Accounts:**
- Kashmir Crafts: `admin@kashmircrafts.com` / `admin123`
- Jammu Handicrafts: `info@jammuguild.com` / `admin123`
- Ladakh Artisans: `contact@ladakhartisans.org` / `admin123`

### Navigation

1. **Admin Dashboard** (Platform Admin only)
   - Manage all organizations
   - View platform statistics
   - Create new organizations

2. **Organization Dashboard**
   - View organization statistics
   - Manage products and users
   - Track supply chain

3. **Product Management**
   - Add/edit products
   - Generate QR codes
   - Track product journey

4. **Blockchain Explorer**
   - View blocks and transactions
   - Search blockchain data
   - Verify product authenticity

5. **Verification System**
   - Scan QR codes
   - Verify product authenticity
   - View complete product journey

## 🏗️ Project Structure

```
artisanchain-python/
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── database/
│   └── database.py        # Database models and operations
├── ui/
│   ├── main_window.py     # Main application window
│   ├── login_window.py    # Login interface
│   ├── admin_dashboard.py # Admin dashboard
│   ├── organization_management.py # Organization management
│   ├── user_management.py # User management
│   ├── product_management.py # Product management
│   ├── blockchain_explorer.py # Blockchain explorer
│   ├── verification_system.py # Product verification
│   ├── organization_dashboard.py # Organization dashboard
│   └── subscription_billing.py # Subscription & billing
└── utils/
    └── config.py          # Application configuration
```

## 🎨 UI Components

### Main Windows
- **Login Window**: Secure authentication system
- **Main Window**: Tabbed interface with navigation
- **Admin Dashboard**: Platform-wide statistics and management
- **Organization Dashboard**: Organization-specific view

### Management Interfaces
- **Organization Management**: Create, edit, and manage organizations
- **User Management**: Invite and manage users with role-based access
- **Product Management**: Register products with blockchain integration
- **Subscription & Billing**: Plan management and billing history

### Blockchain Features
- **Blockchain Explorer**: View blocks, transactions, and product history
- **Verification System**: QR code scanning and product authentication
- **Supply Chain Tracking**: Complete product journey visualization

## 🔐 Security Features

- **Multi-tenant data isolation**
- **Role-based access control**
- **Blockchain-verified transactions**
- **Secure authentication system**
- **Data encryption and integrity

## 📊 Database Schema

The application uses SQLite with the following main tables:

- **organizations**: Multi-tenant organization data
- **users**: User accounts with role-based permissions
- **artisans**: Artisan profiles and verification
- **products**: Product registration and tracking
- **transactions**: Blockchain transaction records
- **supply_chain_nodes**: Distribution network nodes
- **subscriptions**: Subscription and billing data
- **invitations**: User invitation system

## 🌟 Key Features

### For Platform Administrators
- Create and manage multiple organizations
- Monitor platform usage and revenue
- Manage subscription plans
- View comprehensive analytics

### For Organization Owners
- Custom branding and domain setup
- User and permission management
- Product registration and tracking
- Supply chain visibility

### For Artisans
- Product registration and authentication
- Journey tracking
- Direct customer connection
- Fair price recognition

### For Consumers
- QR code verification
- Product authenticity guarantee
- Complete journey transparency
- Artisan information

## 💰 Business Model

### Revenue Streams
1. **Subscription Fees**: Monthly recurring revenue from organizations
2. **Transaction Fees**: Small percentage on premium features
3. **Custom Development**: Paid customizations
4. **Training Services**: Implementation and training fees

### Target Market
- Handicraft cooperatives
- Individual artisans
- Export companies
- Government handicraft boards
- NGOs and development agencies

## 🚀 Future Enhancements

1. **Mobile Applications**: iOS and Android apps
2. **Advanced Analytics**: AI-powered insights
3. **Marketplace Integration**: Connect artisans with buyers
4. **International Expansion**: Multi-language and currency support
5. **IoT Integration**: Real-time sensor data
6. **Smart Contracts**: Automated payment and royalty distribution

## 📞 Support

For support and inquiries:
- Email: support@artisanchain.com
- Documentation: [Link to documentation]
- Community Forum: [Link to forum]

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

We welcome contributions! Please read our contributing guidelines and submit pull requests to the repository.

---

**ArtisanChain** - Preserving Cultural Heritage Through Blockchain Technology 🎨