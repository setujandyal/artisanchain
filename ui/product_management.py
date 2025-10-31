"""
Product Management Interface
For managing handicraft products in the supply chain
"""

import tkinter as tk
from tkinter import ttk, messagebox
import qrcode
from PIL import Image, ImageTk
import uuid
import hashlib
from datetime import datetime

class ProductManagement(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.setup_ui()
        self.load_products()
        
    def setup_ui(self):
        """Setup the product management UI"""
        # Title
        title_label = ttk.Label(self, text="Product Management", style='Title.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Organization info
        org_frame = ttk.Frame(self)
        org_frame.pack(fill=tk.X, pady=(0, 10))
        
        org_label = ttk.Label(org_frame, text=f"Organization: {self.app.current_organization['name']}", 
                             style='Subheading.TLabel')
        org_label.pack(side=tk.LEFT)
        
        # Search and filter frame
        search_frame = ttk.Frame(self)
        search_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Search
        ttk.Label(search_frame, text="Search:").pack(side=tk.LEFT, padx=5)
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.filter_products)
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side=tk.LEFT, padx=5)
        
        # Category filter
        ttk.Label(search_frame, text="Category:").pack(side=tk.LEFT, padx=(20, 5))
        self.category_var = tk.StringVar(value="all")
        category_combo = ttk.Combobox(search_frame, textvariable=self.category_var,
                                      values=["all"] + self.app.config.PRODUCT_CATEGORIES,
                                      state="readonly", width=15)
        category_combo.pack(side=tk.LEFT, padx=5)
        category_combo.bind('<<ComboboxSelected>>', self.filter_products)
        
        # Status filter
        ttk.Label(search_frame, text="Status:").pack(side=tk.LEFT, padx=(20, 5))
        self.status_var = tk.StringVar(value="all")
        status_combo = ttk.Combobox(search_frame, textvariable=self.status_var,
                                    values=["all", "manufactured", "in_transit", "delivered", "quality_check"],
                                    state="readonly", width=15)
        status_combo.pack(side=tk.LEFT, padx=5)
        status_combo.bind('<<ComboboxSelected>>', self.filter_products)
        
        # Buttons
        ttk.Button(search_frame, text="Add Product", command=self.show_add_product_dialog).pack(side=tk.RIGHT, padx=5)
        ttk.Button(search_frame, text="Refresh", command=self.load_products).pack(side=tk.RIGHT, padx=5)
        
        # Products table
        self.create_products_table()
        
        # Details panel
        self.create_details_panel()
        
        # Statistics
        self.create_statistics_panel()
        
    def create_products_table(self):
        """Create products table"""
        table_frame = ttk.LabelFrame(self, text="Products", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create treeview
        columns = ('Product ID', 'Name', 'Category', 'Status', 'Artisan', 'Price', 'Created')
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
        self.tree.bind('<<TreeviewSelect>>', self.on_product_select)
        self.tree.bind('<Double-1>', self.on_product_double_click)
        
    def create_details_panel(self):
        """Create product details panel"""
        details_frame = ttk.LabelFrame(self, text="Product Details", padding=10)
        details_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(details_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Basic info tab
        basic_frame = ttk.Frame(self.notebook)
        self.notebook.add(basic_frame, text="Basic Info")
        
        self.basic_labels = {}
        basic_fields = [
            ("Product ID:", "product_id"),
            ("Name:", "name"),
            ("Category:", "category"),
            ("Status:", "status"),
            ("Price:", "price"),
            ("Artisan:", "artisan_name"),
            ("Current Location:", "current_location"),
            ("Created:", "created_at")
        ]
        
        for i, (label_text, field_name) in enumerate(basic_fields):
            row = i // 2
            col = i % 2
            
            frame = ttk.Frame(basic_frame)
            frame.grid(row=row, column=col, sticky=tk.W, padx=5, pady=2)
            
            label = ttk.Label(frame, text=label_text, width=15)
            label.pack(side=tk.LEFT)
            
            value_label = ttk.Label(frame, text="-", width=25)
            value_label.pack(side=tk.LEFT)
            self.basic_labels[field_name] = value_label
        
        # Details tab
        details_tab_frame = ttk.Frame(self.notebook)
        self.notebook.add(details_tab_frame, text="Details")
        
        self.details_text = tk.Text(details_tab_frame, height=8, width=50)
        self.details_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # QR Code tab
        qr_frame = ttk.Frame(self.notebook)
        self.notebook.add(qr_frame, text="QR Code")
        
        self.qr_label = ttk.Label(qr_frame, text="Select a product to view QR code")
        self.qr_label.pack(pady=20)
        
        # Action buttons
        button_frame = ttk.Frame(details_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.edit_button = ttk.Button(button_frame, text="Edit", command=self.edit_product, state=tk.DISABLED)
        self.edit_button.pack(side=tk.LEFT, padx=5)
        
        self.qr_button = ttk.Button(button_frame, text="Generate QR", command=self.generate_qr_code, state=tk.DISABLED)
        self.qr_button.pack(side=tk.LEFT, padx=5)
        
        self.track_button = ttk.Button(button_frame, text="Track", command=self.track_product, state=tk.DISABLED)
        self.track_button.pack(side=tk.LEFT, padx=5)
        
        self.delete_button = ttk.Button(button_frame, text="Delete", command=self.delete_product, state=tk.DISABLED)
        self.delete_button.pack(side=tk.LEFT, padx=5)
        
    def create_statistics_panel(self):
        """Create product statistics panel"""
        stats_frame = ttk.LabelFrame(self, text="Product Statistics", padding=10)
        stats_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Get statistics
        stats = self.get_product_statistics()
        
        # Create stat cards
        cards = [
            ("Total Products", stats['total_products']),
            ("Manufactured", stats['manufactured']),
            ("In Transit", stats['in_transit']),
            ("Delivered", stats['delivered'])
        ]
        
        for i, (title, value) in enumerate(cards):
            card_frame = ttk.Frame(stats_frame)
            card_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0 if i == 0 else 10, 0 if i == len(cards)-1 else 10))
            
            title_label = ttk.Label(card_frame, text=title, font=('Arial', 10))
            title_label.pack()
            
            value_label = ttk.Label(card_frame, text=str(value), font=('Arial', 16, 'bold'))
            value_label.pack()
            
    def load_products(self):
        """Load products from database"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Get products (mock data for now)
        products = self.get_mock_products()
        self.all_products = products
        
        # Add to tree
        for product in products:
            self.tree.insert('', tk.END, values=(
                product['product_id'],
                product['name'],
                product['category'],
                product['status'],
                product['artisan_name'],
                f"₹{product['price']}",
                product['created_at'][:10] if product['created_at'] else 'N/A'
            ))
            
        # Update statistics
        self.update_statistics()
        
    def get_mock_products(self):
        """Get mock products for demonstration"""
        return [
            {
                'id': '1',
                'product_id': 'AK-2024-PSHM-001',
                'name': 'Kashmir Pashmina Shawl',
                'description': 'Hand-woven pure pashmina shawl with traditional Kashmiri embroidery',
                'category': 'Textiles',
                'materials': '100% Pashmina Wool, Silk threads',
                'price': 15000,
                'status': 'manufactured',
                'artisan_name': 'Mohammad Yousuf',
                'current_location': 'Srinagar, Jammu & Kashmir',
                'created_at': '2024-01-15 10:30:00'
            },
            {
                'id': '2',
                'product_id': 'AK-2024-WOOD-023',
                'name': 'Walnut Wood Jewelry Box',
                'description': 'Hand-carved walnut wood box with intricate Kashmiri designs',
                'category': 'Woodwork',
                'materials': 'Walnut Wood, Brass fittings',
                'price': 8500,
                'status': 'in_transit',
                'artisan_name': 'Gulam Nabi',
                'current_location': 'Jammu, Jammu & Kashmir',
                'created_at': '2024-01-14 09:15:00'
            },
            {
                'id': '3',
                'product_id': 'AK-2024-TEXT-045',
                'name': 'Embroidered Suit',
                'description': 'Traditional Kashmiri embroidered suit with fine thread work',
                'category': 'Textiles',
                'materials': 'Silk, Cotton threads',
                'price': 12000,
                'status': 'delivered',
                'artisan_name': 'Fatima Begum',
                'current_location': 'New Delhi, India',
                'created_at': '2024-01-13 16:45:00'
            }
        ]
        
    def filter_products(self, *args):
        """Filter products based on search, category, and status"""
        search_term = self.search_var.get().lower()
        category_filter = self.category_var.get()
        status_filter = self.status_var.get()
        
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Filter and add products
        for product in self.all_products:
            # Apply search filter
            if search_term and search_term not in product['name'].lower() and search_term not in product['description'].lower():
                continue
                
            # Apply category filter
            if category_filter != 'all' and product['category'] != category_filter:
                continue
                
            # Apply status filter
            if status_filter != 'all' and product['status'] != status_filter:
                continue
                
            # Add to tree
            self.tree.insert('', tk.END, values=(
                product['product_id'],
                product['name'],
                product['category'],
                product['status'],
                product['artisan_name'],
                f"₹{product['price']}",
                product['created_at'][:10] if product['created_at'] else 'N/A'
            ))
            
    def on_product_select(self, event):
        """Handle product selection"""
        selection = self.tree.selection()
        if selection:
            # Get selected product
            item = self.tree.item(selection[0])
            product_id = item['values'][0]
            
            # Find product data
            product_data = next((product for product in self.all_products if product['product_id'] == product_id), None)
            
            if product_data:
                # Update details panel
                self.update_details_panel(product_data)
                
                # Enable action buttons
                self.edit_button.config(state=tk.NORMAL)
                self.qr_button.config(state=tk.NORMAL)
                self.track_button.config(state=tk.NORMAL)
                self.delete_button.config(state=tk.NORMAL)
        else:
            # Clear details panel
            self.clear_details_panel()
            
            # Disable action buttons
            self.edit_button.config(state=tk.DISABLED)
            self.qr_button.config(state=tk.DISABLED)
            self.track_button.config(state=tk.DISABLED)
            self.delete_button.config(state=tk.DISABLED)
            
    def on_product_double_click(self, event):
        """Handle product double-click"""
        self.edit_product()
        
    def update_details_panel(self, product_data):
        """Update product details panel"""
        # Update basic info
        self.basic_labels['product_id'].config(text=product_data['product_id'])
        self.basic_labels['name'].config(text=product_data['name'])
        self.basic_labels['category'].config(text=product_data['category'])
        self.basic_labels['status'].config(text=product_data['status'])
        self.basic_labels['price'].config(text=f"₹{product_data['price']}")
        self.basic_labels['artisan_name'].config(text=product_data['artisan_name'])
        self.basic_labels['current_location'].config(text=product_data['current_location'])
        self.basic_labels['created_at'].config(text=product_data['created_at'][:10])
        
        # Update details text
        self.details_text.delete('1.0', tk.END)
        details_text = f"""Description: {product_data['description']}

Materials: {product_data['materials']}

Current Status: {product_data['status'].replace('_', ' ').title()}

Last Updated: {product_data['created_at']}

Blockchain Verification: This product is registered on the ArtisanChain blockchain and can be verified using the QR code.
        """
        self.details_text.insert('1.0', details_text.strip())
        
    def clear_details_panel(self):
        """Clear product details panel"""
        for label in self.basic_labels.values():
            label.config(text="-")
        self.details_text.delete('1.0', tk.END)
        self.qr_label.config(text="Select a product to view QR code")
        
    def get_product_statistics(self):
        """Get product statistics"""
        total_products = len(self.all_products)
        manufactured = len([p for p in self.all_products if p['status'] == 'manufactured'])
        in_transit = len([p for p in self.all_products if p['status'] == 'in_transit'])
        delivered = len([p for p in self.all_products if p['status'] == 'delivered'])
        
        return {
            'total_products': total_products,
            'manufactured': manufactured,
            'in_transit': in_transit,
            'delivered': delivered
        }
        
    def update_statistics(self):
        """Update statistics panel"""
        # Clear existing statistics
        for widget in self.winfo_children():
            if isinstance(widget, ttk.LabelFrame) and "Product Statistics" in str(widget.winfo_children()):
                widget.destroy()
                
        # Recreate statistics panel
        self.create_statistics_panel()
        
    def show_add_product_dialog(self):
        """Show add product dialog"""
        dialog = AddProductDialog(self, self.app)
        self.wait_window(dialog)
        self.load_products()
        
    def edit_product(self):
        """Edit selected product"""
        selection = self.tree.selection()
        if not selection:
            return
            
        item = self.tree.item(selection[0])
        product_id = item['values'][0]
        
        # Find product data
        product_data = next((product for product in self.all_products if product['product_id'] == product_id), None)
        
        if product_data:
            dialog = EditProductDialog(self, self.app, product_data)
            self.wait_window(dialog)
            self.load_products()
            
    def generate_qr_code(self):
        """Generate QR code for selected product"""
        selection = self.tree.selection()
        if not selection:
            return
            
        item = self.tree.item(selection[0])
        product_id = item['values'][0]
        
        # Generate QR code
        qr_url = f"https://artisanchain.com/verify/{product_id}"
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(qr_url)
        qr.make(fit=True)
        
        # Create QR code image
        qr_img = qr.make_image(fill_color="black", back_color="white")
        
        # Convert to PhotoImage
        qr_img = qr_img.resize((200, 200))
        self.qr_photo = ImageTk.PhotoImage(qr_img)
        
        # Update QR code label
        self.qr_label.config(image=self.qr_photo, text="")
        
        # Switch to QR code tab
        self.notebook.select(2)
        
    def track_product(self):
        """Track selected product"""
        selection = self.tree.selection()
        if not selection:
            return
            
        item = self.tree.item(selection[0])
        product_id = item['values'][0]
        
        # Show tracking dialog
        dialog = ProductTrackingDialog(self, self.app, product_id)
        self.wait_window(dialog)
        
    def delete_product(self):
        """Delete selected product"""
        selection = self.tree.selection()
        if not selection:
            return
            
        item = self.tree.item(selection[0])
        product_name = item['values'][1]
        
        if messagebox.askyesno("Delete Product", f"Delete product '{product_name}'? This action cannot be undone."):
            # TODO: Implement delete functionality
            messagebox.showinfo("Success", "Product deleted successfully!")
            self.load_products()

class AddProductDialog(tk.Toplevel):
    """Dialog for adding new product"""
    
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.title("Add New Product")
        self.geometry("600x700")
        self.resizable(False, False)
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the dialog UI"""
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Add New Product", style='Heading.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Create scrollable frame
        canvas = tk.Canvas(main_frame)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Form fields
        fields = [
            ("Product Name:", "name"),
            ("Category:", "category"),
            ("Materials:", "materials"),
            ("Price (₹):", "price"),
            ("Artisan Name:", "artisan_name"),
            ("Current Location:", "current_location")
        ]
        
        self.entries = {}
        
        for label_text, field_name in fields:
            frame = ttk.Frame(scrollable_frame)
            frame.pack(fill=tk.X, pady=5)
            
            label = ttk.Label(frame, text=label_text, width=15)
            label.pack(side=tk.LEFT)
            
            if field_name == "category":
                entry = ttk.Combobox(frame, values=self.app.config.PRODUCT_CATEGORIES, state="readonly")
            else:
                entry = ttk.Entry(frame)
                
            entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
            self.entries[field_name] = entry
        
        # Description
        desc_frame = ttk.Frame(scrollable_frame)
        desc_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(desc_frame, text="Description:", width=15).pack(side=tk.LEFT)
        self.description = tk.Text(desc_frame, height=6)
        self.description.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        # Dimensions and weight
        dimensions_frame = ttk.Frame(scrollable_frame)
        dimensions_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(dimensions_frame, text="Dimensions:", width=15).pack(side=tk.LEFT)
        self.dimensions = ttk.Entry(dimensions_frame)
        self.dimensions.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
        self.dimensions.insert(0, "30x20x5 cm")
        
        weight_frame = ttk.Frame(scrollable_frame)
        weight_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(weight_frame, text="Weight (kg):", width=15).pack(side=tk.LEFT)
        self.weight = ttk.Entry(weight_frame)
        self.weight.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
        self.weight.insert(0, "0.5")
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        ttk.Button(button_frame, text="Add Product", command=self.add_product).pack(side=tk.RIGHT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.destroy).pack(side=tk.RIGHT)
        
    def add_product(self):
        """Add the product"""
        # Get form data
        product_data = {
            'name': self.entries['name'].get().strip(),
            'category': self.entries['category'].get(),
            'materials': self.entries['materials'].get().strip(),
            'price': float(self.entries['price'].get() or 0),
            'artisan_name': self.entries['artisan_name'].get().strip(),
            'current_location': self.entries['current_location'].get().strip(),
            'description': self.description.get('1.0', tk.END).strip(),
            'dimensions': self.dimensions.get().strip(),
            'weight': float(self.weight.get() or 0)
        }
        
        # Validate required fields
        if not product_data['name'] or not product_data['category'] or not product_data['artisan_name']:
            messagebox.showerror("Error", "Name, category, and artisan name are required")
            return
            
        # Generate product ID
        product_data['product_id'] = f"AK-{datetime.now().year()}-{product_data['category'][:4].upper()}-{str(uuid.uuid4())[:8]}"
        
        # TODO: Save to database
        messagebox.showinfo("Success", f"Product '{product_data['name']}' added successfully!\nProduct ID: {product_data['product_id']}")
        self.destroy()

class EditProductDialog(tk.Toplevel):
    """Dialog for editing product"""
    
    def __init__(self, parent, app, product_data):
        super().__init__(parent)
        self.app = app
        self.product_data = product_data
        self.title(f"Edit Product: {product_data['name']}")
        self.geometry("600x700")
        self.resizable(False, False)
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the dialog UI"""
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Edit Product", style='Heading.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Product ID (read-only)
        id_frame = ttk.Frame(main_frame)
        id_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(id_frame, text="Product ID:", width=15).pack(side=tk.LEFT)
        id_label = ttk.Label(id_frame, text=self.product_data['product_id'], font=('Arial', 10, 'bold'))
        id_label.pack(side=tk.LEFT, padx=(10, 0))
        
        # Form fields
        fields = [
            ("Product Name:", "name"),
            ("Category:", "category"),
            ("Materials:", "materials"),
            ("Price (₹):", "price"),
            ("Artisan Name:", "artisan_name"),
            ("Current Location:", "current_location"),
            ("Status:", "status")
        ]
        
        self.entries = {}
        
        for label_text, field_name in fields:
            frame = ttk.Frame(main_frame)
            frame.pack(fill=tk.X, pady=5)
            
            label = ttk.Label(frame, text=label_text, width=15)
            label.pack(side=tk.LEFT)
            
            if field_name in ["category", "status"]:
                if field_name == "category":
                    values = self.app.config.PRODUCT_CATEGORIES
                else:
                    values = ["manufactured", "in_transit", "delivered", "quality_check"]
                entry = ttk.Combobox(frame, values=values, state="readonly")
                entry.set(self.product_data.get(field_name, ''))
            else:
                entry = ttk.Entry(frame)
                entry.insert(0, str(self.product_data.get(field_name, '')))
                
            entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
            self.entries[field_name] = entry
        
        # Description
        desc_frame = ttk.Frame(main_frame)
        desc_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(desc_frame, text="Description:", width=15).pack(side=tk.LEFT)
        self.description = tk.Text(desc_frame, height=6)
        self.description.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0))
        self.description.insert('1.0', self.product_data.get('description', ''))
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        ttk.Button(button_frame, text="Save Changes", command=self.save_changes).pack(side=tk.RIGHT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.destroy).pack(side=tk.RIGHT)
        
    def save_changes(self):
        """Save product changes"""
        # Get form data
        updated_data = {
            'name': self.entries['name'].get().strip(),
            'category': self.entries['category'].get(),
            'materials': self.entries['materials'].get().strip(),
            'price': float(self.entries['price'].get() or 0),
            'artisan_name': self.entries['artisan_name'].get().strip(),
            'current_location': self.entries['current_location'].get().strip(),
            'status': self.entries['status'].get(),
            'description': self.description.get('1.0', tk.END).strip()
        }
        
        # Validate required fields
        if not updated_data['name'] or not updated_data['category'] or not updated_data['artisan_name']:
            messagebox.showerror("Error", "Name, category, and artisan name are required")
            return
            
        # TODO: Update database
        messagebox.showinfo("Success", "Product updated successfully!")
        self.destroy()

class ProductTrackingDialog(tk.Toplevel):
    """Dialog for tracking product"""
    
    def __init__(self, parent, app, product_id):
        super().__init__(parent)
        self.app = app
        self.product_id = product_id
        self.title(f"Track Product: {product_id}")
        self.geometry("800x600")
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the tracking dialog UI"""
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text=f"Tracking: {self.product_id}", style='Heading.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Tracking timeline
        timeline_frame = ttk.LabelFrame(main_frame, text="Tracking Timeline", padding=10)
        timeline_frame.pack(fill=tk.BOTH, expand=True)
        
        # Mock tracking data
        tracking_events = [
            {
                'location': 'Srinagar Workshop',
                'timestamp': '2024-01-15 10:30:00',
                'status': 'Product created and registered',
                'icon': '🏭'
            },
            {
                'location': 'Quality Control',
                'timestamp': '2024-01-15 14:20:00',
                'status': 'Quality check completed',
                'icon': '✅'
            },
            {
                'location': 'Regional Distribution',
                'timestamp': '2024-01-16 09:15:00',
                'status': 'Shipped to regional center',
                'icon': '📦'
            },
            {
                'location': 'Main Hub',
                'timestamp': '2024-01-18 16:45:00',
                'status': 'Arrived at main distribution hub',
                'icon': '🏢'
            }
        ]
        
        # Create timeline
        for i, event in enumerate(tracking_events):
            event_frame = ttk.Frame(timeline_frame)
            event_frame.pack(fill=tk.X, pady=10)
            
            # Icon and status
            icon_label = ttk.Label(event_frame, text=event['icon'], font=('Arial', 16))
            icon_label.pack(side=tk.LEFT, padx=(0, 10))
            
            # Event details
            details_frame = ttk.Frame(event_frame)
            details_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
            
            location_label = ttk.Label(details_frame, text=event['location'], font=('Arial', 12, 'bold'))
            location_label.pack(anchor=tk.W)
            
            status_label = ttk.Label(details_frame, text=event['status'])
            status_label.pack(anchor=tk.W)
            
            time_label = ttk.Label(details_frame, text=event['timestamp'], foreground='gray')
            time_label.pack(anchor=tk.W)
            
            # Separator
            if i < len(tracking_events) - 1:
                separator = ttk.Frame(timeline_frame)
                separator.pack(fill=tk.X, pady=5)
                ttk.Separator(separator, orient=tk.HORIZONTAL).pack(fill=tk.X)
        
        # Close button
        close_button = ttk.Button(main_frame, text="Close", command=self.destroy)
        close_button.pack(pady=(20, 0))