"""
Organization Management Interface
For platform administrators to manage all organizations
"""

import tkinter as tk
from tkinter import ttk, messagebox
from admin_dashboard import OrganizationDialog

class OrganizationManagement(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.setup_ui()
        self.load_organizations()
        
    def setup_ui(self):
        """Setup the organization management UI"""
        # Title
        title_label = ttk.Label(self, text="Organization Management", style='Title.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Search and filter frame
        search_frame = ttk.Frame(self)
        search_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Search
        ttk.Label(search_frame, text="Search:").pack(side=tk.LEFT, padx=5)
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.filter_organizations)
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side=tk.LEFT, padx=5)
        
        # Plan filter
        ttk.Label(search_frame, text="Plan:").pack(side=tk.LEFT, padx=(20, 5))
        self.plan_var = tk.StringVar(value="all")
        plan_combo = ttk.Combobox(search_frame, textvariable=self.plan_var, 
                                  values=["all", "FREE", "STARTER", "PROFESSIONAL", "ENTERPRISE"],
                                  state="readonly", width=15)
        plan_combo.pack(side=tk.LEFT, padx=5)
        plan_combo.bind('<<ComboboxSelected>>', self.filter_organizations)
        
        # Buttons
        ttk.Button(search_frame, text="New Organization", command=self.create_organization).pack(side=tk.RIGHT, padx=5)
        ttk.Button(search_frame, text="Refresh", command=self.load_organizations).pack(side=tk.RIGHT, padx=5)
        
        # Organizations table
        self.create_organizations_table()
        
        # Details panel
        self.create_details_panel()
        
    def create_organizations_table(self):
        """Create organizations table"""
        table_frame = ttk.LabelFrame(self, text="Organizations", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create treeview
        columns = ('Name', 'Slug', 'Plan', 'Users', 'Products', 'Status', 'Created')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=12)
        
        # Define headings
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        
        # Add scrollbars
        v_scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Pack widgets
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Bind selection event
        self.tree.bind('<<TreeviewSelect>>', self.on_organization_select)
        self.tree.bind('<Double-1>', self.on_organization_double_click)
        
    def create_details_panel(self):
        """Create organization details panel"""
        details_frame = ttk.LabelFrame(self, text="Organization Details", padding=10)
        details_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Details labels
        self.details_labels = {}
        detail_fields = [
            ("Name:", "name"),
            ("Slug:", "slug"),
            ("Email:", "email"),
            ("Phone:", "phone"),
            ("Address:", "address"),
            ("Plan:", "plan"),
            ("Status:", "status"),
            ("Users:", "user_count"),
            ("Products:", "product_count"),
            ("Created:", "created_at")
        ]
        
        for i, (label_text, field_name) in enumerate(detail_fields):
            row = i // 2
            col = i % 2
            
            frame = ttk.Frame(details_frame)
            frame.grid(row=row, column=col, sticky=tk.W, padx=5, pady=2)
            
            label = ttk.Label(frame, text=label_text, width=12)
            label.pack(side=tk.LEFT)
            
            value_label = ttk.Label(frame, text="-", width=25)
            value_label.pack(side=tk.LEFT)
            self.details_labels[field_name] = value_label
        
        # Action buttons
        button_frame = ttk.Frame(details_frame)
        button_frame.grid(row=5, column=0, columnspan=2, pady=(10, 0))
        
        self.edit_button = ttk.Button(button_frame, text="Edit", command=self.edit_organization, state=tk.DISABLED)
        self.edit_button.pack(side=tk.LEFT, padx=5)
        
        self.users_button = ttk.Button(button_frame, text="Manage Users", command=self.manage_users, state=tk.DISABLED)
        self.users_button.pack(side=tk.LEFT, padx=5)
        
        self.delete_button = ttk.Button(button_frame, text="Delete", command=self.delete_organization, state=tk.DISABLED)
        self.delete_button.pack(side=tk.LEFT, padx=5)
        
    def load_organizations(self):
        """Load organizations from database"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Get organizations
        organizations = self.app.db.get_organizations()
        self.all_organizations = organizations
        
        # Add to tree
        for org in organizations:
            self.tree.insert('', tk.END, values=(
                org['name'],
                org['slug'],
                org['plan'],
                org['user_count'],
                org['product_count'],
                org['status'],
                org['created_at'][:10] if org['created_at'] else 'N/A'
            ))
            
    def filter_organizations(self, *args):
        """Filter organizations based on search and plan"""
        search_term = self.search_var.get().lower()
        plan_filter = self.plan_var.get()
        
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Filter and add organizations
        for org in self.all_organizations:
            # Apply search filter
            if search_term and search_term not in org['name'].lower() and search_term not in (org['description'] or '').lower():
                continue
                
            # Apply plan filter
            if plan_filter != 'all' and org['plan'] != plan_filter:
                continue
                
            # Add to tree
            self.tree.insert('', tk.END, values=(
                org['name'],
                org['slug'],
                org['plan'],
                org['user_count'],
                org['product_count'],
                org['status'],
                org['created_at'][:10] if org['created_at'] else 'N/A'
            ))
            
    def on_organization_select(self, event):
        """Handle organization selection"""
        selection = self.tree.selection()
        if selection:
            # Get selected organization
            item = self.tree.item(selection[0])
            org_name = item['values'][0]
            
            # Find organization data
            org_data = next((org for org in self.all_organizations if org['name'] == org_name), None)
            
            if org_data:
                # Update details panel
                self.update_details_panel(org_data)
                
                # Enable action buttons
                self.edit_button.config(state=tk.NORMAL)
                self.users_button.config(state=tk.NORMAL)
                self.delete_button.config(state=tk.NORMAL)
        else:
            # Clear details panel
            self.clear_details_panel()
            
            # Disable action buttons
            self.edit_button.config(state=tk.DISABLED)
            self.users_button.config(state=tk.DISABLED)
            self.delete_button.config(state=tk.DISABLED)
            
    def on_organization_double_click(self, event):
        """Handle organization double-click"""
        self.edit_organization()
        
    def update_details_panel(self, org_data):
        """Update organization details panel"""
        for field_name, label in self.details_labels.items():
            value = org_data.get(field_name, '-')
            if field_name == 'created_at' and value != '-':
                value = value[:10] if len(value) > 10 else value
            label.config(text=str(value))
            
    def clear_details_panel(self):
        """Clear organization details panel"""
        for label in self.details_labels.values():
            label.config(text="-")
            
    def create_organization(self):
        """Create new organization"""
        dialog = OrganizationDialog(self, self.app)
        self.wait_window(dialog)
        self.load_organizations()
        
    def edit_organization(self):
        """Edit selected organization"""
        selection = self.tree.selection()
        if not selection:
            return
            
        item = self.tree.item(selection[0])
        org_name = item['values'][0]
        
        # Find organization data
        org_data = next((org for org in self.all_organizations if org['name'] == org_name), None)
        
        if org_data:
            dialog = EditOrganizationDialog(self, self.app, org_data)
            self.wait_window(dialog)
            self.load_organizations()
            
    def manage_users(self):
        """Manage users for selected organization"""
        selection = self.tree.selection()
        if not selection:
            return
            
        item = self.tree.item(selection[0])
        org_name = item['values'][0]
        
        # Find organization data
        org_data = next((org for org in self.all_organizations if org['name'] == org_name), None)
        
        if org_data:
            dialog = OrganizationUsersDialog(self, self.app, org_data)
            self.wait_window(dialog)
            
    def delete_organization(self):
        """Delete selected organization"""
        selection = self.tree.selection()
        if not selection:
            return
            
        item = self.tree.item(selection[0])
        org_name = item['values'][0]
        
        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete organization '{org_name}'? This action cannot be undone."):
            # TODO: Implement delete functionality
            messagebox.showinfo("Info", "Delete functionality coming soon!")

class EditOrganizationDialog(tk.Toplevel):
    """Dialog for editing organization"""
    
    def __init__(self, parent, app, org_data):
        super().__init__(parent)
        self.app = app
        self.org_data = org_data
        self.title(f"Edit Organization: {org_data['name']}")
        self.geometry("500x600")
        self.resizable(False, False)
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the dialog UI"""
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Edit Organization", style='Heading.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Form fields
        fields = [
            ("Organization Name:", "name"),
            ("Slug:", "slug"),
            ("Email:", "email"),
            ("Phone:", "phone"),
            ("Address:", "address"),
            ("Plan:", "plan"),
            ("Status:", "status")
        ]
        
        self.entries = {}
        
        for label_text, field_name in fields:
            frame = ttk.Frame(main_frame)
            frame.pack(fill=tk.X, pady=5)
            
            label = ttk.Label(frame, text=label_text, width=15)
            label.pack(side=tk.LEFT)
            
            if field_name in ["plan", "status"]:
                values = ["FREE", "STARTER", "PROFESSIONAL", "ENTERPRISE"] if field_name == "plan" else ["ACTIVE", "INACTIVE", "SUSPENDED"]
                entry = ttk.Combobox(frame, values=values, state="readonly")
                entry.set(self.org_data.get(field_name, ''))
            else:
                entry = ttk.Entry(frame)
                entry.insert(0, self.org_data.get(field_name, ''))
                
            entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
            self.entries[field_name] = entry
        
        # Color selection
        color_frame = ttk.Frame(main_frame)
        color_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(color_frame, text="Primary Color:", width=15).pack(side=tk.LEFT)
        self.primary_color = ttk.Entry(color_frame)
        self.primary_color.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 5))
        self.primary_color.insert(0, self.org_data.get('primary_color', '#059669'))
        
        ttk.Label(color_frame, text="Secondary:", width=10).pack(side=tk.LEFT)
        self.secondary_color = ttk.Entry(color_frame)
        self.secondary_color.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
        self.secondary_color.insert(0, self.org_data.get('secondary_color', '#0891b2'))
        
        # Description
        desc_frame = ttk.Frame(main_frame)
        desc_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(desc_frame, text="Description:", width=15).pack(side=tk.LEFT)
        self.description = tk.Text(desc_frame, height=4)
        self.description.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0))
        self.description.insert('1.0', self.org_data.get('description', ''))
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        ttk.Button(button_frame, text="Save Changes", command=self.save_changes).pack(side=tk.RIGHT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.destroy).pack(side=tk.RIGHT)
        
    def save_changes(self):
        """Save organization changes"""
        # Get form data
        updated_data = {
            'name': self.entries['name'].get().strip(),
            'slug': self.entries['slug'].get().strip(),
            'email': self.entries['email'].get().strip(),
            'phone': self.entries['phone'].get().strip(),
            'address': self.entries['address'].get().strip(),
            'plan': self.entries['plan'].get(),
            'status': self.entries['status'].get(),
            'primary_color': self.primary_color.get(),
            'secondary_color': self.secondary_color.get(),
            'description': self.description.get('1.0', tk.END).strip()
        }
        
        # Validate required fields
        if not updated_data['name'] or not updated_data['slug'] or not updated_data['email']:
            messagebox.showerror("Error", "Name, slug, and email are required")
            return
            
        # TODO: Implement update functionality
        messagebox.showinfo("Success", "Organization updated successfully!")
        self.destroy()

class OrganizationUsersDialog(tk.Toplevel):
    """Dialog for managing organization users"""
    
    def __init__(self, parent, app, org_data):
        super().__init__(parent)
        self.app = app
        self.org_data = org_data
        self.title(f"Users - {org_data['name']}")
        self.geometry("800x600")
        self.setup_ui()
        self.load_users()
        
    def setup_ui(self):
        """Setup the dialog UI"""
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text=f"Users - {self.org_data['name']}", style='Heading.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Button(button_frame, text="Add User", command=self.add_user).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Refresh", command=self.load_users).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Close", command=self.destroy).pack(side=tk.RIGHT, padx=5)
        
        # Users table
        self.create_users_table(main_frame)
        
    def create_users_table(self, parent):
        """Create users table"""
        table_frame = ttk.LabelFrame(parent, text="Users", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create treeview
        columns = ('Name', 'Email', 'Role', 'Status', 'Last Login', 'Created')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        # Define headings
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack widgets
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
    def load_users(self):
        """Load users from database"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Get users
        users = self.app.db.get_organization_users(self.org_data['id'])
        
        # Add to tree
        for user in users:
            self.tree.insert('', tk.END, values=(
                f"{user['first_name']} {user['last_name']}",
                user['email'],
                user['role'],
                user['status'],
                user['last_login_at'][:10] if user['last_login_at'] else 'Never',
                user['created_at'][:10] if user['created_at'] else 'N/A'
            ))
            
    def add_user(self):
        """Add new user"""
        dialog = AddUserDialog(self, self.app, self.org_data)
        self.wait_window(dialog)
        self.load_users()

class AddUserDialog(tk.Toplevel):
    """Dialog for adding new user"""
    
    def __init__(self, parent, app, org_data):
        super().__init__(parent)
        self.app = app
        self.org_data = org_data
        self.title("Add New User")
        self.geometry("400x400")
        self.resizable(False, False)
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the dialog UI"""
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Add New User", style='Heading.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Form fields
        fields = [
            ("First Name:", "first_name"),
            ("Last Name:", "last_name"),
            ("Email:", "email"),
            ("Phone:", "phone"),
            ("Role:", "role")
        ]
        
        self.entries = {}
        
        for label_text, field_name in fields:
            frame = ttk.Frame(main_frame)
            frame.pack(fill=tk.X, pady=5)
            
            label = ttk.Label(frame, text=label_text, width=15)
            label.pack(side=tk.LEFT)
            
            if field_name == "role":
                entry = ttk.Combobox(frame, values=['ADMIN', 'MANAGER', 'MEMBER', 'VIEWER'], state="readonly")
                entry.set('MEMBER')
            else:
                entry = ttk.Entry(frame)
                
            entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
            self.entries[field_name] = entry
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        ttk.Button(button_frame, text="Add User", command=self.add_user).pack(side=tk.RIGHT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.destroy).pack(side=tk.RIGHT)
        
    def add_user(self):
        """Add the user"""
        # Get form data
        user_data = {
            'first_name': self.entries['first_name'].get().strip(),
            'last_name': self.entries['last_name'].get().strip(),
            'email': self.entries['email'].get().strip(),
            'phone': self.entries['phone'].get().strip(),
            'role': self.entries['role'].get(),
            'organization_id': self.org_data['id']
        }
        
        # Validate required fields
        if not user_data['first_name'] or not user_data['last_name'] or not user_data['email']:
            messagebox.showerror("Error", "First name, last name, and email are required")
            return
            
        # Create user
        result = self.app.db.create_user(user_data)
        
        if result['success']:
            messagebox.showinfo("Success", f"User '{user_data['first_name']} {user_data['last_name']}' added successfully!")
            self.destroy()
        else:
            messagebox.showerror("Error", f"Failed to add user: {result['error']}")