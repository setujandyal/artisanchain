"""
Admin Dashboard for ArtisanChain
Platform-wide administration interface
"""

import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.dates as mdates
from datetime import datetime, timedelta
import random

class AdminDashboard(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.setup_ui()
        self.load_data()
        
    def setup_ui(self):
        """Setup the admin dashboard UI"""
        # Title
        title_label = ttk.Label(self, text="Admin Dashboard", style='Title.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Stats cards
        self.create_stats_cards()
        
        # Charts section
        charts_frame = ttk.Frame(self)
        charts_frame.pack(fill=tk.BOTH, expand=True, pady=20)
        
        # Left column - Organization Growth Chart
        left_frame = ttk.Frame(charts_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        self.create_growth_chart(left_frame)
        
        # Right column - Plan Distribution
        right_frame = ttk.Frame(charts_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        self.create_plan_chart(right_frame)
        
        # Recent organizations table
        self.create_recent_organizations_table()
        
    def create_stats_cards(self):
        """Create statistics cards"""
        stats_frame = ttk.Frame(self)
        stats_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Get statistics
        stats = self.get_platform_stats()
        
        # Create cards
        cards = [
            ("Total Organizations", stats['total_orgs'], "#059669"),
            ("Total Users", stats['total_users'], "#0891b2"),
            ("Total Products", stats['total_products'], "#7c3aed"),
            ("Active Organizations", stats['active_orgs'], "#dc2626")
        ]
        
        for i, (title, value, color) in enumerate(cards):
            card_frame = ttk.LabelFrame(stats_frame, text=title, padding=20)
            card_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0 if i == 0 else 10, 0 if i == len(cards)-1 else 10))
            
            value_label = ttk.Label(card_frame, text=str(value), font=('Arial', 24, 'bold'))
            value_label.pack()
            
    def create_growth_chart(self, parent):
        """Create organization growth chart"""
        chart_frame = ttk.LabelFrame(parent, text="Organization Growth", padding=10)
        chart_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create matplotlib figure
        fig, ax = plt.subplots(figsize=(6, 4))
        
        # Generate sample data
        dates = [datetime.now() - timedelta(days=x) for x in range(30, 0, -1)]
        growth = [random.randint(0, 5) for _ in range(30)]
        cumulative = [sum(growth[:i+1]) for i in range(30)]
        
        # Plot
        ax.plot(dates, cumulative, marker='o', linewidth=2, markersize=4)
        ax.set_title('Organizations Over Last 30 Days')
        ax.set_xlabel('Date')
        ax.set_ylabel('Total Organizations')
        ax.grid(True, alpha=0.3)
        
        # Format x-axis
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%m/%d'))
        plt.xticks(rotation=45)
        
        plt.tight_layout()
        
        # Embed in tkinter
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
    def create_plan_chart(self, parent):
        """Create plan distribution chart"""
        chart_frame = ttk.LabelFrame(parent, text="Plan Distribution", padding=10)
        chart_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create matplotlib figure
        fig, ax = plt.subplots(figsize=(6, 4))
        
        # Get plan data
        plan_data = self.get_plan_distribution()
        
        # Plot pie chart
        plans = list(plan_data.keys())
        counts = list(plan_data.values())
        colors = ['#94a3b8', '#3b82f6', '#8b5cf6', '#10b981']
        
        ax.pie(counts, labels=plans, autopct='%1.1f%%', colors=colors, startangle=90)
        ax.set_title('Subscription Plans')
        
        plt.tight_layout()
        
        # Embed in tkinter
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
    def create_recent_organizations_table(self):
        """Create recent organizations table"""
        table_frame = ttk.LabelFrame(self, text="Recent Organizations", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True, pady=(20, 0))
        
        # Create treeview
        columns = ('Name', 'Plan', 'Users', 'Products', 'Status', 'Created')
        tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=8)
        
        # Define headings
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack widgets
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Add sample data
        organizations = self.app.db.get_organizations()
        for org in organizations[:10]:  # Show first 10
            tree.insert('', tk.END, values=(
                org['name'],
                org['plan'],
                org['user_count'],
                org['product_count'],
                org['status'],
                org['created_at'][:10] if org['created_at'] else 'N/A'
            ))
        
        # Bind double-click to view details
        tree.bind('<Double-1>', self.on_organization_double_click)
        
        # Action buttons
        button_frame = ttk.Frame(table_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(button_frame, text="Refresh", command=self.load_data).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="View All", command=self.view_all_organizations).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="New Organization", command=self.create_organization).pack(side=tk.LEFT, padx=5)
        
    def get_platform_stats(self):
        """Get platform statistics"""
        organizations = self.app.db.get_organizations()
        
        total_orgs = len(organizations)
        active_orgs = len([org for org in organizations if org['status'] == 'ACTIVE'])
        total_users = sum(org['user_count'] for org in organizations)
        total_products = sum(org['product_count'] for org in organizations)
        
        return {
            'total_orgs': total_orgs,
            'active_orgs': active_orgs,
            'total_users': total_users,
            'total_products': total_products
        }
        
    def get_plan_distribution(self):
        """Get plan distribution"""
        organizations = self.app.db.get_organizations()
        plan_counts = {}
        
        for org in organizations:
            plan = org['plan']
            plan_counts[plan] = plan_counts.get(plan, 0) + 1
            
        return plan_counts
        
    def load_data(self):
        """Reload dashboard data"""
        # Clear and recreate charts and tables
        for widget in self.winfo_children():
            widget.destroy()
        self.setup_ui()
        
    def on_organization_double_click(self, event):
        """Handle organization double-click"""
        tree = event.widget
        selection = tree.selection()
        if selection:
            item = tree.item(selection[0])
            org_name = item['values'][0]
            messagebox.showinfo("Organization Details", f"Selected: {org_name}")
            
    def view_all_organizations(self):
        """View all organizations"""
        # Switch to organization management
        if hasattr(self.app.main_window, 'show_organization_management'):
            self.app.main_window.show_organization_management()
            
    def create_organization(self):
        """Create new organization"""
        # Create organization dialog
        dialog = OrganizationDialog(self, self.app)
        self.wait_window(dialog)
        self.load_data()  # Refresh data

class OrganizationDialog(tk.Toplevel):
    """Dialog for creating new organization"""
    
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.title("Create New Organization")
        self.geometry("500x600")
        self.resizable(False, False)
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the dialog UI"""
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Create New Organization", style='Heading.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Form fields
        fields = [
            ("Organization Name:", "name"),
            ("Slug:", "slug"),
            ("Email:", "email"),
            ("Phone:", "phone"),
            ("Address:", "address"),
            ("Plan:", "plan")
        ]
        
        self.entries = {}
        
        for label_text, field_name in fields:
            frame = ttk.Frame(main_frame)
            frame.pack(fill=tk.X, pady=5)
            
            label = ttk.Label(frame, text=label_text, width=15)
            label.pack(side=tk.LEFT)
            
            if field_name == "plan":
                entry = ttk.Combobox(frame, values=['FREE', 'STARTER', 'PROFESSIONAL', 'ENTERPRISE'])
                entry.set('FREE')
            else:
                entry = ttk.Entry(frame)
                
            entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
            self.entries[field_name] = entry
        
        # Color selection
        color_frame = ttk.Frame(main_frame)
        color_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(color_frame, text="Primary Color:", width=15).pack(side=tk.LEFT)
        self.primary_color = ttk.Entry(color_frame)
        self.primary_color.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 5))
        self.primary_color.insert(0, "#059669")
        
        ttk.Label(color_frame, text="Secondary:", width=10).pack(side=tk.LEFT)
        self.secondary_color = ttk.Entry(color_frame)
        self.secondary_color.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
        self.secondary_color.insert(0, "#0891b2")
        
        # Description
        desc_frame = ttk.Frame(main_frame)
        desc_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(desc_frame, text="Description:", width=15).pack(side=tk.LEFT)
        self.description = tk.Text(desc_frame, height=4)
        self.description.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        ttk.Button(button_frame, text="Create", command=self.create_organization).pack(side=tk.RIGHT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.destroy).pack(side=tk.RIGHT)
        
    def create_organization(self):
        """Create the organization"""
        # Get form data
        org_data = {
            'name': self.entries['name'].get().strip(),
            'slug': self.entries['slug'].get().strip(),
            'email': self.entries['email'].get().strip(),
            'phone': self.entries['phone'].get().strip(),
            'address': self.entries['address'].get().strip(),
            'plan': self.entries['plan'].get(),
            'primary_color': self.primary_color.get(),
            'secondary_color': self.secondary_color.get(),
            'description': self.description.get('1.0', tk.END).strip()
        }
        
        # Validate required fields
        if not org_data['name'] or not org_data['slug'] or not org_data['email']:
            messagebox.showerror("Error", "Name, slug, and email are required")
            return
            
        # Create organization
        result = self.app.db.create_organization(org_data)
        
        if result['success']:
            messagebox.showinfo("Success", f"Organization '{org_data['name']}' created successfully!")
            self.destroy()
        else:
            messagebox.showerror("Error", f"Failed to create organization: {result['error']}")