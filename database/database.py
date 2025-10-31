"""
Database models and connection for ArtisanChain
Multi-tenant SaaS Platform
"""

import sqlite3
import hashlib
import uuid
from datetime import datetime
import json

class Database:
    def __init__(self, db_path="artisanchain.db"):
        self.db_path = db_path
        self.connection = None
        
    def connect(self):
        """Create database connection"""
        self.connection = sqlite3.connect(self.db_path, check_same_thread=False)
        self.connection.row_factory = sqlite3.Row
        return self.connection
        
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            
    def initialize_database(self):
        """Initialize all database tables"""
        conn = self.connect()
        cursor = conn.cursor()
        
        # Organizations table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS organizations (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                slug TEXT UNIQUE NOT NULL,
                description TEXT,
                logo TEXT,
                primary_color TEXT DEFAULT '#059669',
                secondary_color TEXT DEFAULT '#0891b2',
                domain TEXT UNIQUE,
                email TEXT NOT NULL,
                phone TEXT,
                address TEXT,
                plan TEXT DEFAULT 'FREE',
                status TEXT DEFAULT 'ACTIVE',
                max_users INTEGER DEFAULT 5,
                max_products INTEGER DEFAULT 50,
                settings TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id TEXT PRIMARY KEY,
                email TEXT NOT NULL,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                phone TEXT,
                avatar TEXT,
                role TEXT DEFAULT 'MEMBER',
                status TEXT DEFAULT 'ACTIVE',
                last_login_at TIMESTAMP,
                organization_id TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (organization_id) REFERENCES organizations (id) ON DELETE CASCADE,
                UNIQUE(organization_id, email)
            )
        ''')
        
        # Artisans table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS artisans (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT,
                region TEXT,
                specialty TEXT,
                verified BOOLEAN DEFAULT FALSE,
                code TEXT UNIQUE NOT NULL,
                bio TEXT,
                avatar TEXT,
                organization_id TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (organization_id) REFERENCES organizations (id) ON DELETE CASCADE
            )
        ''')
        
        # Products table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id TEXT PRIMARY KEY,
                product_id TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                description TEXT,
                category TEXT,
                materials TEXT,
                price REAL,
                images TEXT,
                current_owner TEXT,
                current_location TEXT,
                status TEXT DEFAULT 'manufactured',
                qr_code TEXT,
                weight REAL,
                dimensions TEXT,
                tags TEXT,
                organization_id TEXT NOT NULL,
                artisan_id TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (organization_id) REFERENCES organizations (id) ON DELETE CASCADE,
                FOREIGN KEY (artisan_id) REFERENCES artisans (id)
            )
        ''')
        
        # Transactions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id TEXT PRIMARY KEY,
                product_id TEXT NOT NULL,
                from_location TEXT,
                to_location TEXT,
                location TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                block_hash TEXT,
                transaction_hash TEXT,
                notes TEXT,
                temperature REAL,
                humidity REAL,
                gps_coordinates TEXT,
                FOREIGN KEY (product_id) REFERENCES products (id) ON DELETE CASCADE
            )
        ''')
        
        # Supply Chain Nodes table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS supply_chain_nodes (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                type TEXT,
                location TEXT,
                contact TEXT,
                email TEXT,
                phone TEXT,
                verified BOOLEAN DEFAULT FALSE,
                code TEXT UNIQUE NOT NULL,
                organization_id TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (organization_id) REFERENCES organizations (id) ON DELETE CASCADE
            )
        ''')
        
        # Subscriptions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS subscriptions (
                id TEXT PRIMARY KEY,
                plan TEXT NOT NULL,
                status TEXT DEFAULT 'ACTIVE',
                start_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                end_date TIMESTAMP,
                amount REAL,
                currency TEXT DEFAULT 'USD',
                payment_method TEXT,
                payment_id TEXT,
                organization_id TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (organization_id) REFERENCES organizations (id) ON DELETE CASCADE
            )
        ''')
        
        # Invitations table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS invitations (
                id TEXT PRIMARY KEY,
                email TEXT NOT NULL,
                role TEXT DEFAULT 'MEMBER',
                token TEXT UNIQUE NOT NULL,
                status TEXT DEFAULT 'PENDING',
                expires_at TIMESTAMP,
                organization_id TEXT NOT NULL,
                invited_by TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (organization_id) REFERENCES organizations (id) ON DELETE CASCADE,
                FOREIGN KEY (invited_by) REFERENCES users (id)
            )
        ''')
        
        conn.commit()
        conn.close()
        
        # Create default admin organization and user
        self.create_default_data()
        
    def create_default_data(self):
        """Create default admin organization and user"""
        conn = self.connect()
        cursor = conn.cursor()
        
        # Check if admin organization exists
        cursor.execute("SELECT * FROM organizations WHERE slug = 'admin'")
        if not cursor.fetchone():
            # Create admin organization
            org_id = str(uuid.uuid4())
            cursor.execute('''
                INSERT INTO organizations (
                    id, name, slug, email, plan, status, 
                    primary_color, secondary_color
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                org_id, 'ArtisanChain Admin', 'admin', 'admin@artisanchain.com',
                'ENTERPRISE', 'ACTIVE', '#059669', '#0891b2'
            ))
            
            # Create admin user
            user_id = str(uuid.uuid4())
            password_hash = self.hash_password('admin123')
            cursor.execute('''
                INSERT INTO users (
                    id, email, first_name, last_name, role, 
                    organization_id
                ) VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                user_id, 'admin@artisanchain.com', 'System', 
                'Administrator', 'ADMIN', org_id
            ))
            
            # Create sample organizations
            self.create_sample_organizations()
            
        conn.commit()
        conn.close()
        
    def create_sample_organizations(self):
        """Create sample organizations for demonstration"""
        conn = self.connect()
        cursor = conn.cursor()
        
        sample_orgs = [
            {
                'name': 'Kashmir Crafts Cooperative',
                'slug': 'kashmir-crafts',
                'email': 'admin@kashmircrafts.com',
                'phone': '+91-194-1234567',
                'address': 'Srinagar, Jammu & Kashmir',
                'plan': 'PROFESSIONAL',
                'primary_color': '#059669',
                'secondary_color': '#0891b2',
                'description': 'A collective of traditional Kashmiri artisans preserving centuries-old craftsmanship'
            },
            {
                'name': 'Jammu Handicrafts Guild',
                'slug': 'jammu-handicrafts',
                'email': 'info@jammuguild.com',
                'phone': '+91-191-9876543',
                'address': 'Jammu, Jammu & Kashmir',
                'plan': 'STARTER',
                'primary_color': '#dc2626',
                'secondary_color': '#f59e0b',
                'description': 'Promoting traditional Jammu handicrafts and supporting local artisans'
            },
            {
                'name': 'Ladakh Artisans Collective',
                'slug': 'ladakh-artisans',
                'email': 'contact@ladakhartisans.org',
                'address': 'Leh, Ladakh',
                'plan': 'FREE',
                'primary_color': '#7c3aed',
                'secondary_color': '#ec4899',
                'description': 'Preserving Ladakhi traditional arts and crafts'
            }
        ]
        
        for org_data in sample_orgs:
            # Check if organization already exists
            cursor.execute("SELECT * FROM organizations WHERE slug = ?", (org_data['slug'],))
            if not cursor.fetchone():
                org_id = str(uuid.uuid4())
                cursor.execute('''
                    INSERT INTO organizations (
                        id, name, slug, email, phone, address, plan,
                        primary_color, secondary_color, description
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    org_id, org_data['name'], org_data['slug'], 
                    org_data['email'], org_data['phone'], org_data['address'],
                    org_data['plan'], org_data['primary_color'], 
                    org_data['secondary_color'], org_data['description']
                ))
                
                # Create admin user for each organization
                user_id = str(uuid.uuid4())
                cursor.execute('''
                    INSERT INTO users (
                        id, email, first_name, last_name, role, 
                        organization_id
                    ) VALUES (?, ?, ?, ?, ?, ?)
                ''', (
                    user_id, org_data['email'], 'Admin', 
                    'User', 'ADMIN', org_id
                ))
                
        conn.commit()
        conn.close()
        
    def hash_password(self, password):
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
        
    def authenticate_user(self, email, password):
        """Authenticate user login"""
        conn = self.connect()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT u.*, o.name as org_name, o.slug as org_slug, 
                   o.primary_color, o.secondary_color, o.plan
            FROM users u
            JOIN organizations o ON u.organization_id = o.id
            WHERE u.email = ? AND u.status = 'ACTIVE'
        ''', (email,))
        
        user = cursor.fetchone()
        conn.close()
        
        if user:
            # For demo purposes, we'll skip password verification
            # In production, verify against hashed password
            return dict(user)
        return None
        
    def get_organizations(self, search=None, plan=None):
        """Get all organizations with optional filtering"""
        conn = self.connect()
        cursor = conn.cursor()
        
        query = '''
            SELECT o.*, 
                   COUNT(DISTINCT u.id) as user_count,
                   COUNT(DISTINCT p.id) as product_count
            FROM organizations o
            LEFT JOIN users u ON o.id = u.organization_id
            LEFT JOIN products p ON o.id = p.organization_id
        '''
        params = []
        
        conditions = []
        if search:
            conditions.append("(o.name LIKE ? OR o.description LIKE ?)")
            params.extend([f'%{search}%', f'%{search}%'])
        if plan:
            conditions.append("o.plan = ?")
            params.append(plan)
            
        if conditions:
            query += " WHERE " + " AND ".join(conditions)
            
        query += " GROUP BY o.id ORDER BY o.created_at DESC"
        
        cursor.execute(query, params)
        organizations = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return organizations
        
    def create_organization(self, org_data):
        """Create new organization"""
        conn = self.connect()
        cursor = conn.cursor()
        
        try:
            org_id = str(uuid.uuid4())
            
            cursor.execute('''
                INSERT INTO organizations (
                    id, name, slug, email, phone, address, plan,
                    primary_color, secondary_color, domain, description,
                    max_users, max_products
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                org_id, org_data['name'], org_data['slug'], 
                org_data['email'], org_data.get('phone'), 
                org_data.get('address'), org_data.get('plan', 'FREE'),
                org_data.get('primary_color', '#059669'),
                org_data.get('secondary_color', '#0891b2'),
                org_data.get('domain'), org_data.get('description'),
                self.get_max_users(org_data.get('plan', 'FREE')),
                self.get_max_products(org_data.get('plan', 'FREE'))
            ))
            
            # Create admin user
            user_id = str(uuid.uuid4())
            cursor.execute('''
                INSERT INTO users (
                    id, email, first_name, last_name, role, 
                    organization_id
                ) VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                user_id, org_data['email'], 'Admin', 
                'User', 'ADMIN', org_id
            ))
            
            conn.commit()
            return {'id': org_id, 'success': True}
            
        except sqlite3.IntegrityError as e:
            conn.rollback()
            return {'success': False, 'error': str(e)}
        finally:
            conn.close()
            
    def get_max_users(self, plan):
        """Get maximum users for plan"""
        limits = {
            'FREE': 5,
            'STARTER': 15,
            'PROFESSIONAL': 50,
            'ENTERPRISE': 999
        }
        return limits.get(plan, 5)
        
    def get_max_products(self, plan):
        """Get maximum products for plan"""
        limits = {
            'FREE': 50,
            'STARTER': 200,
            'PROFESSIONAL': 1000,
            'ENTERPRISE': 99999
        }
        return limits.get(plan, 50)
        
    def get_organization_users(self, organization_id, role=None):
        """Get users for an organization"""
        conn = self.connect()
        cursor = conn.cursor()
        
        query = "SELECT * FROM users WHERE organization_id = ?"
        params = [organization_id]
        
        if role:
            query += " AND role = ?"
            params.append(role)
            
        query += " ORDER BY created_at DESC"
        
        cursor.execute(query, params)
        users = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return users
        
    def create_user(self, user_data):
        """Create new user"""
        conn = self.connect()
        cursor = conn.cursor()
        
        try:
            user_id = str(uuid.uuid4())
            
            cursor.execute('''
                INSERT INTO users (
                    id, email, first_name, last_name, phone, role,
                    organization_id
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                user_id, user_data['email'], user_data['first_name'],
                user_data['last_name'], user_data.get('phone'),
                user_data.get('role', 'MEMBER'), user_data['organization_id']
            ))
            
            conn.commit()
            return {'id': user_id, 'success': True}
            
        except sqlite3.IntegrityError as e:
            conn.rollback()
            return {'success': False, 'error': str(e)}
        finally:
            conn.close()