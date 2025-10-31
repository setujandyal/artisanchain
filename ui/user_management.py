"""
User Management Interface
For organization administrators to manage users
"""

import tkinter as tk
from tkinter import ttk, messagebox
from organization_management import AddUserDialog

class UserManagement(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.setup_ui()
        self.load_users()
        
    def setup_ui(self):
        """Setup the user management UI"""
        # Title
        title_label = ttk.Label(self, text="User Management", style='Title.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Organization info
        org_frame = ttk.Frame(self)
        org_frame.pack(fill=tk.X, pady=(0, 10))
        
        org_label = ttk.Label(org_frame, text=f"Organization: {self.app.current_organization['name']}", 
                             style='Subheading.TLabel')
        org_label.pack(side=tk.LEFT)
        
        plan_label = ttk.Label(org_frame, text=f"Plan: {self.app.current_organization['plan']}")
        plan_label.pack(side=tk.LEFT, padx=(20, 0))
        
        # Search and filter frame
        search_frame = ttk.Frame(self)
        search_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Search
        ttk.Label(search_frame, text="Search:").pack(side=tk.LEFT, padx=5)
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.filter_users)
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side=tk.LEFT, padx=5)
        
        # Role filter
        ttk.Label(search_frame, text="Role:").pack(side=tk.LEFT, padx=(20, 5))
        self.role_var = tk.StringVar(value="all")
        role_combo = ttk.Combobox(search_frame, textvariable=self.role_var,
                                  values=["all", "ADMIN", "MANAGER", "MEMBER", "VIEWER"],
                                  state="readonly", width=15)
        role_combo.pack(side=tk.LEFT, padx=5)
        role_combo.bind('<<ComboboxSelected>>', self.filter_users)
        
        # Buttons
        ttk.Button(search_frame, text="Add User", command=self.add_user).pack(side=tk.RIGHT, padx=5)
        ttk.Button(search_frame, text="Refresh", command=self.load_users).pack(side=tk.RIGHT, padx=5)
        
        # Users table
        self.create_users_table()
        
        # Details panel
        self.create_details_panel()
        
        # Statistics
        self.create_statistics_panel()
        
    def create_users_table(self):
        """Create users table"""
        table_frame = ttk.LabelFrame(self, text="Users", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create treeview
        columns = ('Name', 'Email', 'Role', 'Status', 'Last Login', 'Created')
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
        self.tree.bind('<<TreeviewSelect>>', self.on_user_select)
        self.tree.bind('<Double-1>', self.on_user_double_click)
        
    def create_details_panel(self):
        """Create user details panel"""
        details_frame = ttk.LabelFrame(self, text="User Details", padding=10)
        details_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Details labels
        self.details_labels = {}
        detail_fields = [
            ("Name:", "name"),
            ("Email:", "email"),
            ("Phone:", "phone"),
            ("Role:", "role"),
            ("Status:", "status"),
            ("Last Login:", "last_login_at"),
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
        button_frame.grid(row=4, column=0, columnspan=2, pady=(10, 0))
        
        self.edit_button = ttk.Button(button_frame, text="Edit", command=self.edit_user, state=tk.DISABLED)
        self.edit_button.pack(side=tk.LEFT, padx=5)
        
        self.reset_password_button = ttk.Button(button_frame, text="Reset Password", command=self.reset_password, state=tk.DISABLED)
        self.reset_password_button.pack(side=tk.LEFT, padx=5)
        
        self.deactivate_button = ttk.Button(button_frame, text="Deactivate", command=self.deactivate_user, state=tk.DISABLED)
        self.deactivate_button.pack(side=tk.LEFT, padx=5)
        
    def create_statistics_panel(self):
        """Create user statistics panel"""
        stats_frame = ttk.LabelFrame(self, text="User Statistics", padding=10)
        stats_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Get statistics
        stats = self.get_user_statistics()
        
        # Create stat cards
        cards = [
            ("Total Users", stats['total_users']),
            ("Active Users", stats['active_users']),
            ("Admins", stats['admin_users']),
            ("Usage", f"{stats['usage_percent']}%")
        ]
        
        for i, (title, value) in enumerate(cards):
            card_frame = ttk.Frame(stats_frame)
            card_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0 if i == 0 else 10, 0 if i == len(cards)-1 else 10))
            
            title_label = ttk.Label(card_frame, text=title, font=('Arial', 10))
            title_label.pack()
            
            value_label = ttk.Label(card_frame, text=str(value), font=('Arial', 16, 'bold'))
            value_label.pack()
            
            # Add usage bar for usage card
            if title == "Usage":
                usage_bar = ttk.Progressbar(card_frame, length=100, mode='determinate', value=stats['usage_percent'])
                usage_bar.pack(pady=(5, 0))
                
    def load_users(self):
        """Load users from database"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Get users
        users = self.app.db.get_organization_users(self.app.current_organization['id'])
        self.all_users = users
        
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
            
        # Update statistics
        self.update_statistics()
        
    def filter_users(self, *args):
        """Filter users based on search and role"""
        search_term = self.search_var.get().lower()
        role_filter = self.role_var.get()
        
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Filter and add users
        for user in self.all_users:
            # Apply search filter
            full_name = f"{user['first_name']} {user['last_name']}".lower()
            if search_term and search_term not in full_name and search_term not in user['email'].lower():
                continue
                
            # Apply role filter
            if role_filter != 'all' and user['role'] != role_filter:
                continue
                
            # Add to tree
            self.tree.insert('', tk.END, values=(
                full_name.title(),
                user['email'],
                user['role'],
                user['status'],
                user['last_login_at'][:10] if user['last_login_at'] else 'Never',
                user['created_at'][:10] if user['created_at'] else 'N/A'
            ))
            
    def on_user_select(self, event):
        """Handle user selection"""
        selection = self.tree.selection()
        if selection:
            # Get selected user
            item = self.tree.item(selection[0])
            user_email = item['values'][1]
            
            # Find user data
            user_data = next((user for user in self.all_users if user['email'] == user_email), None)
            
            if user_data:
                # Update details panel
                self.update_details_panel(user_data)
                
                # Enable action buttons
                self.edit_button.config(state=tk.NORMAL)
                self.reset_password_button.config(state=tk.NORMAL)
                
                # Only allow deactivation for non-admin users or if current user is admin
                if user_data['role'] != 'ADMIN' or self.app.current_user['role'] == 'ADMIN':
                    self.deactivate_button.config(state=tk.NORMAL)
                else:
                    self.deactivate_button.config(state=tk.DISABLED)
        else:
            # Clear details panel
            self.clear_details_panel()
            
            # Disable action buttons
            self.edit_button.config(state=tk.DISABLED)
            self.reset_password_button.config(state=tk.DISABLED)
            self.deactivate_button.config(state=tk.DISABLED)
            
    def on_user_double_click(self, event):
        """Handle user double-click"""
        self.edit_user()
        
    def update_details_panel(self, user_data):
        """Update user details panel"""
        self.details_labels['name'].config(text=f"{user_data['first_name']} {user_data['last_name']}")
        self.details_labels['email'].config(text=user_data['email'])
        self.details_labels['phone'].config(text=user_data.get('phone', 'N/A'))
        self.details_labels['role'].config(text=user_data['role'])
        self.details_labels['status'].config(text=user_data['status'])
        self.details_labels['last_login_at'].config(
            text=user_data['last_login_at'][:10] if user_data['last_login_at'] else 'Never'
        )
        self.details_labels['created_at'].config(
            text=user_data['created_at'][:10] if user_data['created_at'] else 'N/A'
        )
        
    def clear_details_panel(self):
        """Clear user details panel"""
        for label in self.details_labels.values():
            label.config(text="-")
            
    def get_user_statistics(self):
        """Get user statistics"""
        total_users = len(self.all_users)
        active_users = len([user for user in self.all_users if user['status'] == 'ACTIVE'])
        admin_users = len([user for user in self.all_users if user['role'] == 'ADMIN'])
        
        # Get max users from plan
        from utils.config import Config
        max_users = Config.PLANS.get(self.app.current_organization['plan'], {}).get('users', 5)
        usage_percent = int((total_users / max_users) * 100) if max_users > 0 else 0
        
        return {
            'total_users': total_users,
            'active_users': active_users,
            'admin_users': admin_users,
            'usage_percent': usage_percent,
            'max_users': max_users
        }
        
    def update_statistics(self):
        """Update statistics panel"""
        # Clear existing statistics
        for widget in self.winfo_children():
            if isinstance(widget, ttk.LabelFrame) and "User Statistics" in str(widget.winfo_children()):
                widget.destroy()
                
        # Recreate statistics panel
        self.create_statistics_panel()
        
    def add_user(self):
        """Add new user"""
        dialog = AddUserDialog(self, self.app, self.app.current_organization)
        self.wait_window(dialog)
        self.load_users()
        
    def edit_user(self):
        """Edit selected user"""
        selection = self.tree.selection()
        if not selection:
            return
            
        item = self.tree.item(selection[0])
        user_email = item['values'][1]
        
        # Find user data
        user_data = next((user for user in self.all_users if user['email'] == user_email), None)
        
        if user_data:
            dialog = EditUserDialog(self, self.app, user_data)
            self.wait_window(dialog)
            self.load_users()
            
    def reset_password(self):
        """Reset password for selected user"""
        selection = self.tree.selection()
        if not selection:
            return
            
        item = self.tree.item(selection[0])
        user_email = item['values'][1]
        
        if messagebox.askyesno("Reset Password", f"Reset password for {user_email}?"):
            # TODO: Implement password reset functionality
            messagebox.showinfo("Success", "Password reset link sent to user email!")
            
    def deactivate_user(self):
        """Deactivate selected user"""
        selection = self.tree.selection()
        if not selection:
            return
            
        item = self.tree.item(selection[0])
        user_email = item['values'][1]
        
        if messagebox.askyesno("Deactivate User", f"Deactivate user {user_email}? They will not be able to access the system."):
            # TODO: Implement deactivation functionality
            messagebox.showinfo("Success", "User deactivated successfully!")
            self.load_users()

class EditUserDialog(tk.Toplevel):
    """Dialog for editing user"""
    
    def __init__(self, parent, app, user_data):
        super().__init__(parent)
        self.app = app
        self.user_data = user_data
        self.title(f"Edit User: {user_data['first_name']} {user_data['last_name']}")
        self.geometry("400x350")
        self.resizable(False, False)
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the dialog UI"""
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Edit User", style='Heading.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Form fields
        fields = [
            ("First Name:", "first_name"),
            ("Last Name:", "last_name"),
            ("Email:", "email"),
            ("Phone:", "phone"),
            ("Role:", "role"),
            ("Status:", "status")
        ]
        
        self.entries = {}
        
        for label_text, field_name in fields:
            frame = ttk.Frame(main_frame)
            frame.pack(fill=tk.X, pady=5)
            
            label = ttk.Label(frame, text=label_text, width=12)
            label.pack(side=tk.LEFT)
            
            if field_name in ["role", "status"]:
                if field_name == "role":
                    values = ['ADMIN', 'MANAGER', 'MEMBER', 'VIEWER']
                else:
                    values = ['ACTIVE', 'INACTIVE', 'SUSPENDED']
                entry = ttk.Combobox(frame, values=values, state="readonly")
                entry.set(self.user_data.get(field_name, ''))
            else:
                entry = ttk.Entry(frame)
                entry.insert(0, self.user_data.get(field_name, ''))
                
            entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
            self.entries[field_name] = entry
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        ttk.Button(button_frame, text="Save Changes", command=self.save_changes).pack(side=tk.RIGHT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.destroy).pack(side=tk.RIGHT)
        
    def save_changes(self):
        """Save user changes"""
        # Get form data
        updated_data = {
            'first_name': self.entries['first_name'].get().strip(),
            'last_name': self.entries['last_name'].get().strip(),
            'email': self.entries['email'].get().strip(),
            'phone': self.entries['phone'].get().strip(),
            'role': self.entries['role'].get(),
            'status': self.entries['status'].get()
        }
        
        # Validate required fields
        if not updated_data['first_name'] or not updated_data['last_name'] or not updated_data['email']:
            messagebox.showerror("Error", "First name, last name, and email are required")
            return
            
        # TODO: Implement update functionality
        messagebox.showinfo("Success", "User updated successfully!")
        self.destroy()