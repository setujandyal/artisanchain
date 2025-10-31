"""
Organization Dashboard Interface
For organization-specific dashboard view
"""

import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from datetime import datetime, timedelta
import random

class OrganizationDashboard(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.setup_ui()
        self.load_dashboard_data()
        
    def setup_ui(self):
        """Setup the organization dashboard UI"""
        # Title
        title_label = ttk.Label(self, text=f"{self.app.current_organization['name']} Dashboard", style='Title.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Organization info
        org_frame = ttk.Frame(self)
        org_frame.pack(fill=tk.X, pady=(0, 10))
        
        plan_label = ttk.Label(org_frame, text=f"Plan: {self.app.current_organization['plan']}")
        plan_label.pack(side=tk.LEFT)
        
        # Stats cards
        self.create_stats_cards()
        
        # Charts section
        charts_frame = ttk.Frame(self)
        charts_frame.pack(fill=tk.BOTH, expand=True, pady=20)
        
        # Left column - Products chart
        left_frame = ttk.Frame(charts_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        self.create_products_chart(left_frame)
        
        # Right column - Status chart
        right_frame = ttk.Frame(charts_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        self.create_status_chart(right_frame)
        
        # Recent activities
        self.create_recent_activities()
        
    def create_stats_cards(self):
        """Create statistics cards"""
        stats_frame = ttk.Frame(self)
        stats_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Get statistics
        stats = self.get_organization_stats()
        
        # Create cards
        cards = [
            ("Total Products", stats['total_products'], "#059669"),
            ("Active Artisans", stats['active_artisans'], "#0891b2"),
            ("In Transit", stats['in_transit'], "#7c3aed"),
            ("Delivered", stats['delivered'], "#dc2626")
        ]
        
        for i, (title, value, color) in enumerate(cards):
            card_frame = ttk.LabelFrame(stats_frame, text=title, padding=20)
            card_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0 if i == 0 else 10, 0 if i == len(cards)-1 else 10))
            
            value_label = ttk.Label(card_frame, text=str(value), font=('Arial', 24, 'bold'))
            value_label.pack()
            
    def create_products_chart(self, parent):
        """Create products overview chart"""
        chart_frame = ttk.LabelFrame(parent, text="Products Overview", padding=10)
        chart_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create matplotlib figure
        fig, ax = plt.subplots(figsize=(6, 4))
        
        # Generate sample data
        dates = [datetime.now() - timedelta(days=x) for x in range(7, 0, -1)]
        products_added = [random.randint(0, 5) for _ in range(7)]
        
        # Plot
        ax.bar(dates, products_added, color=self.app.current_organization.get('primary_color', '#059669'))
        ax.set_title('Products Added (Last 7 Days)')
        ax.set_xlabel('Date')
        ax.set_ylabel('Products')
        ax.grid(True, alpha=0.3)
        
        # Format x-axis
        ax.xaxis.set_major_formatter(plt.FixedFormatter([d.strftime('%m/%d') for d in dates]))
        plt.xticks(rotation=45)
        
        plt.tight_layout()
        
        # Embed in tkinter
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
    def create_status_chart(self, parent):
        """Create product status distribution chart"""
        chart_frame = ttk.LabelFrame(parent, text="Product Status Distribution", padding=10)
        chart_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create matplotlib figure
        fig, ax = plt.subplots(figsize=(6, 4))
        
        # Get status data
        status_data = self.get_status_distribution()
        
        # Plot pie chart
        statuses = list(status_data.keys())
        counts = list(status_data.values())
        colors = ['#94a3b8', '#3b82f6', '#10b981', '#f59e0b']
        
        ax.pie(counts, labels=statuses, autopct='%1.1f%%', colors=colors, startangle=90)
        ax.set_title('Product Status')
        
        plt.tight_layout()
        
        # Embed in tkinter
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
    def create_recent_activities(self):
        """Create recent activities panel"""
        activities_frame = ttk.LabelFrame(self, text="Recent Activities", padding=10)
        activities_frame.pack(fill=tk.X, pady=(20, 0))
        
        # Create treeview
        columns = ('Time', 'Activity', 'Details')
        tree = ttk.Treeview(activities_frame, columns=columns, show='headings', height=6)
        
        # Define headings
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        
        # Add sample activities
        activities = [
            ('2 hours ago', 'Product Added', 'Kashmir Pashmina Shawl'),
            ('5 hours ago', 'Product Verified', 'Walnut Wood Box'),
            ('1 day ago', 'Artisan Joined', 'Mohammad Yousuf'),
            ('2 days ago', 'Product Delivered', 'Embroidered Suit'),
            ('3 days ago', 'Quality Check', 'Paper Mache Box')
        ]
        
        for activity in activities:
            tree.insert('', tk.END, values=activity)
        
        # Pack widget
        tree.pack(fill=tk.BOTH, expand=True)
        
    def get_organization_stats(self):
        """Get organization statistics"""
        return {
            'total_products': random.randint(50, 200),
            'active_artisans': random.randint(5, 25),
            'in_transit': random.randint(10, 30),
            'delivered': random.randint(30, 100)
        }
        
    def get_status_distribution(self):
        """Get product status distribution"""
        return {
            'Manufactured': random.randint(20, 40),
            'In Transit': random.randint(10, 25),
            'Delivered': random.randint(30, 60),
            'Quality Check': random.randint(5, 15)
        }
        
    def load_dashboard_data(self):
        """Load dashboard data"""
        # Refresh charts and statistics
        pass