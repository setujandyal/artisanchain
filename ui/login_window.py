"""
Login window for ArtisanChain application
"""

import tkinter as tk
from tkinter import ttk, messagebox
import hashlib

class LoginWindow(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the login UI"""
        # Main container
        main_frame = ttk.Frame(self)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=50, pady=50)
        
        # Title
        title_label = ttk.Label(main_frame, text="ArtisanChain", style='Title.TLabel')
        title_label.pack(pady=(0, 10))
        
        subtitle_label = ttk.Label(main_frame, text="Blockchain Supply Chain Management for Handicrafts")
        subtitle_label.pack(pady=(0, 30))
        
        # Login form
        login_frame = ttk.LabelFrame(main_frame, text="Login", padding=30)
        login_frame.pack(fill=tk.BOTH, expand=True)
        
        # Email
        email_label = ttk.Label(login_frame, text="Email:")
        email_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.email_entry = ttk.Entry(login_frame, width=30)
        self.email_entry.pack(fill=tk.X, pady=(0, 15))
        self.email_entry.insert(0, "admin@artisanchain.com")
        
        # Password
        password_label = ttk.Label(login_frame, text="Password:")
        password_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.password_entry = ttk.Entry(login_frame, width=30, show="*")
        self.password_entry.pack(fill=tk.X, pady=(0, 15))
        self.password_entry.insert(0, "admin123")
        
        # Login button
        login_button = ttk.Button(login_frame, text="Login", command=self.login, style='Primary.TButton')
        login_button.pack(fill=tk.X, pady=(0, 10))
        
        # Demo accounts info
        info_frame = ttk.LabelFrame(main_frame, text="Demo Accounts", padding=15)
        info_frame.pack(fill=tk.X, pady=(20, 0))
        
        demo_text = """
Admin: admin@artisanchain.com / admin123
Kashmir Crafts: admin@kashmircrafts.com / admin123
Jammu Handicrafts: info@jammuguild.com / admin123
Ladakh Artisans: contact@ladakhartisans.org / admin123
        """
        
        demo_label = ttk.Label(info_frame, text=demo_text.strip(), justify=tk.LEFT)
        demo_label.pack()
        
        # Bind Enter key to login
        self.password_entry.bind('<Return>', lambda e: self.login())
        
    def login(self):
        """Handle login"""
        email = self.email_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not email or not password:
            messagebox.showerror("Error", "Please enter both email and password")
            return
            
        # Authenticate user
        user = self.app.db.authenticate_user(email, password)
        
        if user:
            # Set current user and organization
            organization = {
                'id': user['organization_id'],
                'name': user['org_name'],
                'slug': user['org_slug'],
                'primary_color': user['primary_color'],
                'secondary_color': user['secondary_color'],
                'plan': user['plan']
            }
            
            self.app.set_current_user(user, organization)
            self.app.show_main_app()
        else:
            messagebox.showerror("Login Failed", "Invalid email or password")