"""
Configuration settings for ArtisanChain
"""

class Config:
    # Application settings
    APP_NAME = "ArtisanChain"
    APP_VERSION = "1.0.0"
    APP_DESCRIPTION = "Blockchain Supply Chain Management for Handicrafts"
    
    # Database settings
    DATABASE_NAME = "artisanchain.db"
    
    # UI Settings
    WINDOW_WIDTH = 1200
    WINDOW_HEIGHT = 800
    MIN_WIDTH = 800
    MIN_HEIGHT = 600
    
    # Colors
    PRIMARY_COLOR = "#059669"
    SECONDARY_COLOR = "#0891b2"
    BACKGROUND_COLOR = "#f8fafc"
    TEXT_COLOR = "#1e293b"
    BORDER_COLOR = "#e2e8f0"
    
    # Subscription Plans
    PLANS = {
        'FREE': {
            'name': 'Free',
            'price': 0,
            'users': 5,
            'products': 50,
            'features': ['Basic tracking', 'Up to 5 users', 'Up to 50 products']
        },
        'STARTER': {
            'name': 'Starter',
            'price': 29,
            'users': 15,
            'products': 200,
            'features': ['Custom branding', 'Up to 15 users', 'Up to 200 products', 'Email support']
        },
        'PROFESSIONAL': {
            'name': 'Professional',
            'price': 99,
            'users': 50,
            'products': 1000,
            'features': ['Custom domain', 'Up to 50 users', 'Up to 1000 products', 'Priority support', 'Advanced analytics']
        },
        'ENTERPRISE': {
            'name': 'Enterprise',
            'price': 499,
            'users': 999,
            'products': 99999,
            'features': ['White-label', 'Unlimited users', 'Unlimited products', 'Dedicated support', 'Custom integrations']
        }
    }
    
    # User Roles
    USER_ROLES = {
        'ADMIN': 'Administrator',
        'MANAGER': 'Manager',
        'MEMBER': 'Member',
        'VIEWER': 'Viewer'
    }
    
    # Product Categories
    PRODUCT_CATEGORIES = [
        'Textiles',
        'Woodwork',
        'Paper Mache',
        'Metalwork',
        'Pottery',
        'Jewelry',
        'Carpets',
        'Other'
    ]
    
    # Regions
    REGIONS = [
        'Srinagar',
        'Jammu',
        'Anantnag',
        'Baramulla',
        'Kupwara',
        'Pulwama',
        'Shopian',
        'Kulgam',
        'Doda',
        'Kathua',
        'Udhampur',
        'Reasi',
        'Ramban',
        'Kishtwar',
        'Poonch',
        'Rajouri',
        'Leh',
        'Kargil'
    ]