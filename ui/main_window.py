"""
Main application window for ArtisanChain
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ui.admin_dashboard import AdminDashboard
from ui.organization_dashboard import OrganizationDashboard
from ui.product_management import ProductManagement
from ui.blockchain_explorer import BlockchainExplorer
from ui.verification_system import VerificationSystem
from ui.user_management import UserManagement
from ui.organization_management import OrganizationManagement

class MainWindow(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.current_frame = None
        
        # Configure root window
        parent.title(f"ArtisanChain - {app.current_organization['name']}")
        parent.geometry("1400x900")
        
        # Apply organization colors
        self.apply_organization_theme()
        
        # Setup UI
        self.setup_ui()
        
    def apply_organization_theme(self):
        """Apply organization-specific theme"""
        if self.app.current_organization:
            primary_color = self.app.current_organization.get('primary_color', '#059669')
            secondary_color = self.app.current_organization.get('secondary_color', '#0891b2')
            
            # Configure styles with organization colors
            style = ttk.Style()
            style.configure('Primary.TButton', background=primary_color, foreground='white')
            style.configure('Secondary.TButton', background=secondary_color, foreground='white')
            
    def setup_ui(self):
        """Setup the main UI"""
        # Create menu bar
        self.create_menu_bar()
        
        # Create toolbar
        self.create_toolbar()
        
        # Create main content area
        self.create_main_content()
        
        # Create status bar
        self.create_status_bar()
        
        # Show default view
        if self.app.current_user['role'] == 'ADMIN' and self.app.current_organization['slug'] == 'admin':
            self.show_admin_dashboard()
        else:
            self.show_organization_dashboard()
            
    def create_menu_bar(self):
        """Create menu bar"""
        menubar = tk.Menu(self)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="New Product", command=self.new_product)
        file_menu.add_command(label="New Artisan", command=self.new_artisan)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.app.quit)
        menubar.add_cascade(label="File", menu=file_menu)
        
        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        view_menu.add_command(label="Dashboard", command=self.show_organization_dashboard)
        view_menu.add_command(label="Products", command=self.show_product_management)
        view_menu.add_command(label="Blockchain Explorer", command=self.show_blockchain_explorer)
        view_menu.add_command(label="Verification", command=self.show_verification_system)
        menubar.add_cascade(label="View", menu=view_menu)
        
        # Management menu
        if self.app.current_user['role'] in ['ADMIN', 'MANAGER']:
            mgmt_menu = tk.Menu(menubar, tearoff=0)
            mgmt_menu.add_command(label="Users", command=self.show_user_management)
            if self.app.current_user['role'] == 'ADMIN' and self.app.current_organization['slug'] == 'admin':
                mgmt_menu.add_command(label="Organizations", command=self.show_organization_management)
            menubar.add_cascade(label="Management", menu=mgmt_menu)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about)
        menubar.add_cascade(label="Help", menu=help_menu)
        
        self.master.config(menu=menubar)
        
    def create_toolbar(self):
        """Create toolbar"""
        toolbar = ttk.Frame(self)
        toolbar.pack(fill=tk.X, padx=5, pady=5)
        
        # Navigation buttons
        ttk.Button(toolbar, text="Dashboard", command=self.show_organization_dashboard).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Products", command=self.show_product_management).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Blockchain", command=self.show_blockchain_explorer).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Verify", command=self.show_verification_system).pack(side=tk.LEFT, padx=2)
        
        # Separator
        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, padx=10, fill=tk.Y)
        
        # Management buttons
        if self.app.current_user['role'] in ['ADMIN', 'MANAGER']:
            ttk.Button(toolbar, text="Users", command=self.show_user_management).pack(side=tk.LEFT, padx=2)
            if self.app.current_user['role'] == 'ADMIN' and self.app.current_organization['slug'] == 'admin':
                ttk.Button(toolbar, text="Organizations", command=self.show_organization_management).pack(side=tk.LEFT, padx=2)
        
        # Right side buttons
        ttk.Button(toolbar, text="Logout", command=self.logout).pack(side=tk.RIGHT, padx=2)
        
        # User info
        user_info = ttk.Label(toolbar, text=f"Welcome, {self.app.current_user['first_name']} ({self.app.current_user['role']})")
        user_info.pack(side=tk.RIGHT, padx=10)
        
    def create_main_content(self):
        """Create main content area"""
        # Main content frame
        self.main_content = ttk.Frame(self)
        self.main_content.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
    def create_status_bar(self):
        """Create status bar"""
        status_bar = ttk.Frame(self)
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Organization info
        org_label = ttk.Label(status_bar, text=f"Organization: {self.app.current_organization['name']} ({self.app.current_organization['plan']})")
        org_label.pack(side=tk.LEFT, padx=5)
        
        # Status
        self.status_label = ttk.Label(status_bar, text="Ready")
        self.status_label.pack(side=tk.RIGHT, padx=5)
        
    def clear_main_content(self):
        """Clear main content area"""
        if self.current_frame:
            self.current_frame.destroy()
            
    def show_admin_dashboard(self):
        """Show admin dashboard"""
        self.clear_main_content()
        self.current_frame = AdminDashboard(self.main_content, self.app)
        self.current_frame.pack(fill=tk.BOTH, expand=True)
        self.status_label.config(text="Admin Dashboard")
        
    def show_organization_dashboard(self):
        """Show organization dashboard"""
        self.clear_main_content()
        self.current_frame = OrganizationDashboard(self.main_content, self.app)
        self.current_frame.pack(fill=tk.BOTH, expand=True)
        self.status_label.config(text="Organization Dashboard")
        
    def show_product_management(self):
        """Show product management"""
        self.clear_main_content()
        self.current_frame = ProductManagement(self.main_content, self.app)
        self.current_frame.pack(fill=tk.BOTH, expand=True)
        self.status_label.config(text="Product Management")
        
    def show_blockchain_explorer(self):
        """Show blockchain explorer"""
        self.clear_main_content()
        self.current_frame = BlockchainExplorer(self.main_content, self.app)
        self.current_frame.pack(fill=tk.BOTH, expand=True)
        self.status_label.config(text="Blockchain Explorer")
        
    def show_verification_system(self):
        """Show verification system"""
        self.clear_main_content()
        self.current_frame = VerificationSystem(self.main_content, self.app)
        self.current_frame.pack(fill=tk.BOTH, expand=True)
        self.status_label.config(text="Product Verification")
        
    def show_user_management(self):
        """Show user management"""
        self.clear_main_content()
        self.current_frame = UserManagement(self.main_content, self.app)
        self.current_frame.pack(fill=tk.BOTH, expand=True)
        self.status_label.config(text="User Management")
        
    def show_organization_management(self):
        """Show organization management"""
        self.clear_main_content()
        self.current_frame = OrganizationManagement(self.main_content, self.app)
        self.current_frame.pack(fill=tk.BOTH, expand=True)
        self.status_label.config(text="Organization Management")
        
    def new_product(self):
        """Create new product"""
        self.show_product_management()
        if hasattr(self.current_frame, 'show_add_product_dialog'):
            self.current_frame.show_add_product_dialog()
            
    def new_artisan(self):
        """Create new artisan"""
        messagebox.showinfo("Info", "Artisan management coming soon!")
        
    def show_about(self):
        """Show about dialog"""
        about_text = """
ArtisanChain v1.0.0

Blockchain Supply Chain Management for Handicrafts

A multi-tenant SaaS platform for tracking and verifying
authentic handicrafts using blockchain technology.

Features:
• Multi-organization support
• Product tracking and verification
• Blockchain integration
• Role-based access control
• Subscription management

© 2024 ArtisanChain. All rights reserved.
        """
        messagebox.showinfo("About ArtisanChain", about_text.strip())
        
    def logout(self):
        """Logout current user"""
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.app.logout()