#!/usr/bin/env python3
"""
ArtisanChain - Blockchain Supply Chain Management for Handicrafts
Multi-tenant SaaS Platform
"""

import tkinter as tk
from tkinter import ttk
import sqlite3
import hashlib
import uuid
from datetime import datetime
import os
import sys

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database.database import Database
from ui.main_window import MainWindow
from ui.login_window import LoginWindow
from utils.config import Config

class ArtisanChainApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("ArtisanChain - Blockchain for Handicrafts")
        self.root.geometry("1200x800")
        self.root.minsize(800, 600)
        
        # Initialize database
        self.db = Database()
        self.db.initialize_database()
        
        # Current user and organization
        self.current_user = None
        self.current_organization = None
        
        # Configure styles
        self.setup_styles()
        
        # Show login window first
        self.show_login()
        
    def setup_styles(self):
        """Setup application styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        style.configure('Title.TLabel', font=('Arial', 24, 'bold'))
        style.configure('Heading.TLabel', font=('Arial', 16, 'bold'))
        style.configure('Subheading.TLabel', font=('Arial', 12, 'bold'))
        style.configure('Primary.TButton', font=('Arial', 10, 'bold'))
        
    def show_login(self):
        """Show login window"""
        self.login_window = LoginWindow(self.root, self)
        self.login_window.pack(fill=tk.BOTH, expand=True)
        
    def show_main_app(self):
        """Show main application window"""
        if hasattr(self, 'login_window'):
            self.login_window.destroy()
            
        self.main_window = MainWindow(self.root, self)
        self.main_window.pack(fill=tk.BOTH, expand=True)
        
    def set_current_user(self, user, organization):
        """Set current user and organization"""
        self.current_user = user
        self.current_organization = organization
        
    def logout(self):
        """Logout current user"""
        self.current_user = None
        self.current_organization = None
        
        # Destroy main window and show login
        if hasattr(self, 'main_window'):
            self.main_window.destroy()
        self.show_login()
        
    def run(self):
        """Run the application"""
        self.root.mainloop()

if __name__ == "__main__":
    app = ArtisanChainApp()
    app.run()