"""
Subscription and Billing Management Interface
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta
import random

class SubscriptionBillingDialog(tk.Toplevel):
    """Dialog for subscription and billing management"""
    
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.title("Subscription & Billing")
        self.geometry("800x600")
        self.resizable(True, True)
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the subscription and billing UI"""
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Subscription & Billing", style='Heading.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Current plan info
        self.create_current_plan_info(main_frame)
        
        # Create notebook for different sections
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True, pady=(20, 0))
        
        # Plans tab
        plans_frame = ttk.Frame(self.notebook)
        self.notebook.add(plans_frame, text="Subscription Plans")
        self.create_plans_tab(plans_frame)
        
        # Billing tab
        billing_frame = ttk.Frame(self.notebook)
        self.notebook.add(billing_frame, text="Billing History")
        self.create_billing_tab(billing_frame)
        
        # Usage tab
        usage_frame = ttk.Frame(self.notebook)
        self.notebook.add(usage_frame, text="Usage Statistics")
        self.create_usage_tab(usage_frame)
        
    def create_current_plan_info(self, parent):
        """Create current plan information panel"""
        info_frame = ttk.LabelFrame(parent, text="Current Subscription", padding=15)
        info_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Current plan details
        current_plan = self.app.current_organization['plan']
        
        details = [
            ("Current Plan:", current_plan),
            ("Status:", "Active"),
            ("Next Billing Date:", (datetime.now() + timedelta(days=30)).strftime('%Y-%m-%d')),
            ("Users Used:", f"{random.randint(1, 10)} / {self.get_max_users(current_plan)}"),
            ("Products Used:", f"{random.randint(20, 100)} / {self.get_max_products(current_plan)}")
        ]
        
        for label_text, value in details:
            frame = ttk.Frame(info_frame)
            frame.pack(fill=tk.X, pady=3)
            
            label = ttk.Label(frame, text=label_text, width=20)
            label.pack(side=tk.LEFT)
            
            value_label = ttk.Label(frame, text=value, font=('Arial', 10, 'bold'))
            value_label.pack(side=tk.LEFT, padx=(10, 0))
        
        # Upgrade button
        if current_plan != 'ENTERPRISE':
            upgrade_button = ttk.Button(info_frame, text="Upgrade Plan", command=self.show_upgrade_dialog)
            upgrade_button.pack(pady=(10, 0))
            
    def create_plans_tab(self, parent):
        """Create subscription plans tab"""
        # Plans container
        plans_container = ttk.Frame(parent, padding=10)
        plans_container.pack(fill=tk.BOTH, expand=True)
        
        # Get plans from config
        from utils.config import Config
        plans = Config.PLANS
        
        # Create plan cards
        for i, (plan_key, plan_data) in enumerate(plans.items()):
            plan_frame = ttk.LabelFrame(plans_container, text=plan_data['name'], padding=15)
            plan_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0 if i == 0 else 10, 0 if i == len(plans)-1 else 10))
            
            # Price
            price_label = ttk.Label(plan_frame, text=f"${plan_data['price']}/month", 
                                   font=('Arial', 16, 'bold'))
            price_label.pack(pady=(0, 10))
            
            # Features
            features_label = ttk.Label(plan_frame, text="Features:", font=('Arial', 11, 'bold'))
            features_label.pack(anchor=tk.W, pady=(10, 5))
            
            for feature in plan_data['features']:
                feature_label = ttk.Label(plan_frame, text=f"• {feature}", font=('Arial', 10))
                feature_label.pack(anchor=tk.W, pady=2)
            
            # Limits
            limits_label = ttk.Label(plan_frame, text="Limits:", font=('Arial', 11, 'bold'))
            limits_label.pack(anchor=tk.W, pady=(10, 5))
            
            limits_text = f"Users: {plan_data['users']}\nProducts: {plan_data['products']}"
            limits_label = ttk.Label(plan_frame, text=limits_text, font=('Arial', 10))
            limits_label.pack(anchor=tk.W)
            
            # Select button
            if plan_key != self.app.current_organization['plan']:
                select_button = ttk.Button(plan_frame, text="Select Plan", 
                                         command=lambda pk=plan_key: self.select_plan(pk))
                select_button.pack(pady=(10, 0))
            else:
                current_label = ttk.Label(plan_frame, text="✓ Current Plan", 
                                         font=('Arial', 10, 'bold'), foreground='green')
                current_label.pack(pady=(10, 0))
                
    def create_billing_tab(self, parent):
        """Create billing history tab"""
        # Billing container
        billing_container = ttk.Frame(parent, padding=10)
        billing_container.pack(fill=tk.BOTH, expand=True)
        
        # Billing table
        table_frame = ttk.LabelFrame(billing_container, text="Billing History", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create treeview
        columns = ('Date', 'Plan', 'Amount', 'Status', 'Payment Method')
        tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=10)
        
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
        
        # Add mock billing data
        billing_data = self.generate_mock_billing_data()
        
        for bill in billing_data:
            tree.insert('', tk.END, values=(
                bill['date'],
                bill['plan'],
                f"${bill['amount']}",
                bill['status'],
                bill['payment_method']
            ))
        
        # Download invoice button
        download_button = ttk.Button(billing_container, text="Download Invoice", 
                                    command=self.download_invoice)
        download_button.pack(pady=(10, 0))
        
    def create_usage_tab(self, parent):
        """Create usage statistics tab"""
        # Usage container
        usage_container = ttk.Frame(parent, padding=10)
        usage_container.pack(fill=tk.BOTH, expand=True)
        
        # Usage statistics
        stats_frame = ttk.LabelFrame(usage_container, text="Usage Statistics", padding=15)
        stats_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Get current usage
        current_plan = self.app.current_organization['plan']
        max_users = self.get_max_users(current_plan)
        max_products = self.get_max_products(current_plan)
        
        users_used = random.randint(1, max_users)
        products_used = random.randint(10, max_products)
        
        # User usage
        user_frame = ttk.Frame(stats_frame)
        user_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(user_frame, text="Users:", width=15).pack(side=tk.LEFT)
        ttk.Label(user_frame, text=f"{users_used} / {max_users}").pack(side=tk.LEFT, padx=(10, 0))
        
        user_progress = ttk.Progressbar(user_frame, length=200, mode='determinate', 
                                       value=(users_used / max_users) * 100)
        user_progress.pack(side=tk.LEFT, padx=(10, 0))
        
        # Product usage
        product_frame = ttk.Frame(stats_frame)
        product_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(product_frame, text="Products:", width=15).pack(side=tk.LEFT)
        ttk.Label(product_frame, text=f"{products_used} / {max_products}").pack(side=tk.LEFT, padx=(10, 0))
        
        product_progress = ttk.Progressbar(product_frame, length=200, mode='determinate',
                                          value=(products_used / max_products) * 100)
        product_progress.pack(side=tk.LEFT, padx=(10, 0))
        
        # Storage usage
        storage_frame = ttk.Frame(stats_frame)
        storage_frame.pack(fill=tk.X, pady=5)
        
        storage_used = random.randint(100, 1000)
        storage_max = 5000
        
        ttk.Label(storage_frame, text="Storage:", width=15).pack(side=tk.LEFT)
        ttk.Label(storage_frame, text=f"{storage_used} MB / {storage_max} MB").pack(side=tk.LEFT, padx=(10, 0))
        
        storage_progress = ttk.Progressbar(storage_frame, length=200, mode='determinate',
                                          value=(storage_used / storage_max) * 100)
        storage_progress.pack(side=tk.LEFT, padx=(10, 0))
        
        # Recommendations
        rec_frame = ttk.LabelFrame(usage_container, text="Recommendations", padding=15)
        rec_frame.pack(fill=tk.X)
        
        if users_used > max_users * 0.8:
            ttk.Label(rec_frame, text="⚠️ You're approaching your user limit. Consider upgrading your plan.", 
                      foreground='orange').pack(anchor=tk.W, pady=2)
                      
        if products_used > max_products * 0.8:
            ttk.Label(rec_frame, text="⚠️ You're approaching your product limit. Consider upgrading your plan.", 
                      foreground='orange').pack(anchor=tk.W, pady=2)
                      
        if current_plan == 'FREE':
            ttk.Label(rec_frame, text="💡 Upgrade to a paid plan to unlock more features and higher limits.", 
                      foreground='blue').pack(anchor=tk.W, pady=2)
                      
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
        
    def generate_mock_billing_data(self):
        """Generate mock billing data"""
        billing_data = []
        base_date = datetime.now()
        
        for i in range(6):
            date = base_date - timedelta(days=30 * i)
            plan = random.choice(['FREE', 'STARTER', 'PROFESSIONAL'])
            amount = random.choice([0, 29, 99])
            status = 'Paid' if amount > 0 else 'Free'
            payment_method = random.choice(['Credit Card', 'PayPal', 'Bank Transfer']) if amount > 0 else 'N/A'
            
            billing_data.append({
                'date': date.strftime('%Y-%m-%d'),
                'plan': plan,
                'amount': amount,
                'status': status,
                'payment_method': payment_method
            })
            
        return billing_data
        
    def show_upgrade_dialog(self):
        """Show upgrade plan dialog"""
        dialog = UpgradePlanDialog(self, self.app)
        self.wait_window(dialog)
        
    def select_plan(self, plan_key):
        """Select a subscription plan"""
        from utils.config import Config
        plan_data = Config.PLANS[plan_key]
        
        if messagebox.askyesno("Confirm Plan Change", 
                               f"Are you sure you want to change to the {plan_data['name']} plan?\n\nPrice: ${plan_data['price']}/month\n\nThis change will take effect immediately."):
            messagebox.showinfo("Success", f"Successfully upgraded to {plan_data['name']} plan!")
            # TODO: Update organization plan in database
            self.destroy()
            
    def download_invoice(self):
        """Download invoice"""
        messagebox.showinfo("Download Invoice", "Invoice download functionality would be implemented here.")

class UpgradePlanDialog(tk.Toplevel):
    """Dialog for upgrading subscription plan"""
    
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.title("Upgrade Subscription")
        self.geometry("500x400")
        self.resizable(False, False)
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the upgrade dialog UI"""
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Upgrade Your Subscription", style='Heading.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Current plan
        current_frame = ttk.Frame(main_frame)
        current_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(current_frame, text="Current Plan:", width=15).pack(side=tk.LEFT)
        current_label = ttk.Label(current_frame, text=self.app.current_organization['plan'], 
                                font=('Arial', 12, 'bold'))
        current_label.pack(side=tk.LEFT, padx=(10, 0))
        
        # Available plans
        plans_frame = ttk.LabelFrame(main_frame, text="Available Plans", padding=10)
        plans_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        from utils.config import Config
        plans = Config.PLANS
        
        self.plan_var = tk.StringVar()
        
        for plan_key, plan_data in plans.items():
            if plan_key != self.app.current_organization['plan'] and plan_key != 'FREE':
                radio_frame = ttk.Frame(plans_frame)
                radio_frame.pack(fill=tk.X, pady=5)
                
                radio = ttk.Radiobutton(radio_frame, text=f"{plan_data['name']} - ${plan_data['price']}/month",
                                       variable=self.plan_var, value=plan_key)
                radio.pack(side=tk.LEFT)
                
                details_label = ttk.Label(radio_frame, text=f"({plan_data['users']} users, {plan_data['products']} products)",
                                        font=('Arial', 9), foreground='gray')
                details_label.pack(side=tk.LEFT, padx=(10, 0))
        
        # Payment method
        payment_frame = ttk.LabelFrame(main_frame, text="Payment Method", padding=10)
        payment_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.payment_var = tk.StringVar(value="Credit Card")
        
        ttk.Radiobutton(payment_frame, text="Credit Card", variable=self.payment_var, 
                       value="Credit Card").pack(anchor=tk.W)
        ttk.Radiobutton(payment_frame, text="PayPal", variable=self.payment_var, 
                       value="PayPal").pack(anchor=tk.W)
        ttk.Radiobutton(payment_frame, text="Bank Transfer", variable=self.payment_var, 
                       value="Bank Transfer").pack(anchor=tk.W)
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X)
        
        ttk.Button(button_frame, text="Upgrade Now", command=self.upgrade_plan).pack(side=tk.RIGHT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.destroy).pack(side=tk.RIGHT)
        
    def upgrade_plan(self):
        """Upgrade the subscription plan"""
        selected_plan = self.plan_var.get()
        payment_method = self.payment_var.get()
        
        if not selected_plan:
            messagebox.showerror("Error", "Please select a plan to upgrade to")
            return
            
        from utils.config import Config
        plan_data = Config.PLANS[selected_plan]
        
        if messagebox.askyesno("Confirm Upgrade", 
                               f"Upgrade to {plan_data['name']} plan?\n\nPrice: ${plan_data['price']}/month\nPayment Method: {payment_method}\n\nFirst payment will be processed immediately."):
            messagebox.showinfo("Success", f"Successfully upgraded to {plan_data['name']} plan!")
            self.destroy()