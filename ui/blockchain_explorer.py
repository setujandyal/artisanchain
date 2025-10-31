"""
Blockchain Explorer Interface
For exploring blockchain transactions and blocks
"""

import tkinter as tk
from tkinter import ttk, messagebox
import hashlib
import random
from datetime import datetime, timedelta

class BlockchainExplorer(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.setup_ui()
        self.load_blockchain_data()
        
    def setup_ui(self):
        """Setup the blockchain explorer UI"""
        # Title
        title_label = ttk.Label(self, text="Blockchain Explorer", style='Title.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Organization info
        org_frame = ttk.Frame(self)
        org_frame.pack(fill=tk.X, pady=(0, 10))
        
        org_label = ttk.Label(org_frame, text=f"Organization: {self.app.current_organization['name']}", 
                             style='Subheading.TLabel')
        org_label.pack(side=tk.LEFT)
        
        # Search frame
        search_frame = ttk.Frame(self)
        search_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(search_frame, text="Search:").pack(side=tk.LEFT, padx=5)
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=40)
        search_entry.pack(side=tk.LEFT, padx=5)
        search_entry.bind('<Return>', self.search_blockchain)
        
        ttk.Button(search_frame, text="Search", command=self.search_blockchain).pack(side=tk.LEFT, padx=5)
        ttk.Button(search_frame, text="Refresh", command=self.load_blockchain_data).pack(side=tk.RIGHT, padx=5)
        
        # Network statistics
        self.create_network_stats()
        
        # Create notebook for different views
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        
        # Latest blocks tab
        self.blocks_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.blocks_frame, text="Latest Blocks")
        self.create_blocks_view()
        
        # Transactions tab
        self.transactions_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.transactions_frame, text="Transactions")
        self.create_transactions_view()
        
        # Products tab
        self.products_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.products_frame, text="Tracked Products")
        self.create_products_view()
        
    def create_network_stats(self):
        """Create network statistics panel"""
        stats_frame = ttk.LabelFrame(self, text="Network Statistics", padding=10)
        stats_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Get statistics
        stats = self.get_network_statistics()
        
        # Create stat cards
        cards = [
            ("Total Blocks", stats['total_blocks']),
            ("Total Transactions", stats['total_transactions']),
            ("Tracked Products", stats['tracked_products']),
            ("Active Nodes", stats['active_nodes'])
        ]
        
        for i, (title, value) in enumerate(cards):
            card_frame = ttk.Frame(stats_frame)
            card_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0 if i == 0 else 10, 0 if i == len(cards)-1 else 10))
            
            title_label = ttk.Label(card_frame, text=title, font=('Arial', 10))
            title_label.pack()
            
            value_label = ttk.Label(card_frame, text=str(value), font=('Arial', 16, 'bold'))
            value_label.pack()
            
    def create_blocks_view(self):
        """Create latest blocks view"""
        # Blocks table
        table_frame = ttk.LabelFrame(self.blocks_frame, text="Latest Blocks", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create treeview
        columns = ('Block #', 'Hash', 'Transactions', 'Timestamp', 'Validator')
        self.blocks_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        # Define headings
        for col in columns:
            self.blocks_tree.heading(col, text=col)
            if col == 'Hash':
                self.blocks_tree.column(col, width=300)
            else:
                self.blocks_tree.column(col, width=120)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.blocks_tree.yview)
        self.blocks_tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack widgets
        self.blocks_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind selection event
        self.blocks_tree.bind('<<TreeviewSelect>>', self.on_block_select)
        self.blocks_tree.bind('<Double-1>', self.on_block_double_click)
        
    def create_transactions_view(self):
        """Create transactions view"""
        # Transactions table
        table_frame = ttk.LabelFrame(self.transactions_frame, text="Recent Transactions", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create treeview
        columns = ('Hash', 'Block #', 'Type', 'From', 'To', 'Timestamp')
        self.transactions_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        # Define headings
        for col in columns:
            self.transactions_tree.heading(col, text=col)
            if col == 'Hash':
                self.transactions_tree.column(col, width=250)
            else:
                self.transactions_tree.column(col, width=100)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.transactions_tree.yview)
        self.transactions_tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack widgets
        self.transactions_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind selection event
        self.transactions_tree.bind('<<TreeviewSelect>>', self.on_transaction_select)
        self.transactions_tree.bind('<Double-1>', self.on_transaction_double_click)
        
    def create_products_view(self):
        """Create tracked products view"""
        # Products table
        table_frame = ttk.LabelFrame(self.products_frame, text="Tracked Products", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create treeview
        columns = ('Product ID', 'Name', 'Status', 'Transactions', 'Last Updated')
        self.products_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        # Define headings
        for col in columns:
            self.products_tree.heading(col, text=col)
            self.products_tree.column(col, width=120)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.products_tree.yview)
        self.products_tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack widgets
        self.products_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind selection event
        self.products_tree.bind('<<TreeviewSelect>>', self.on_product_select)
        self.products_tree.bind('<Double-1>', self.on_product_double_click)
        
    def load_blockchain_data(self):
        """Load blockchain data"""
        # Load blocks
        self.load_blocks()
        
        # Load transactions
        self.load_transactions()
        
        # Load products
        self.load_products()
        
        # Update network statistics
        self.update_network_stats()
        
    def load_blocks(self):
        """Load latest blocks"""
        # Clear existing items
        for item in self.blocks_tree.get_children():
            self.blocks_tree.delete(item)
        
        # Generate mock blocks
        blocks = self.generate_mock_blocks()
        
        # Add to tree
        for block in blocks:
            self.blocks_tree.insert('', tk.END, values=(
                block['number'],
                block['hash'][:20] + '...',
                block['transaction_count'],
                block['timestamp'],
                block['validator']
            ))
            
    def load_transactions(self):
        """Load recent transactions"""
        # Clear existing items
        for item in self.transactions_tree.get_children():
            self.transactions_tree.delete(item)
        
        # Generate mock transactions
        transactions = self.generate_mock_transactions()
        
        # Add to tree
        for tx in transactions:
            self.transactions_tree.insert('', tk.END, values=(
                tx['hash'][:20] + '...',
                tx['block_number'],
                tx['type'],
                tx['from'][:15] + '...',
                tx['to'][:15] + '...',
                tx['timestamp']
            ))
            
    def load_products(self):
        """Load tracked products"""
        # Clear existing items
        for item in self.products_tree.get_children():
            self.products_tree.delete(item)
        
        # Generate mock products
        products = self.generate_mock_products()
        
        # Add to tree
        for product in products:
            self.products_tree.insert('', tk.END, values=(
                product['product_id'],
                product['name'],
                product['status'],
                product['transaction_count'],
                product['last_updated']
            ))
            
    def generate_mock_blocks(self):
        """Generate mock blockchain blocks"""
        blocks = []
        base_time = datetime.now()
        
        for i in range(20):
            block_number = 15423 - i
            timestamp = base_time - timedelta(minutes=i*5)
            
            # Generate block hash
            block_data = f"block_{block_number}_{timestamp.isoformat()}"
            block_hash = hashlib.sha256(block_data.encode()).hexdigest()
            
            # Random transaction count
            tx_count = random.randint(5, 25)
            
            blocks.append({
                'number': block_number,
                'hash': block_hash,
                'transaction_count': tx_count,
                'timestamp': timestamp.strftime('%Y-%m-%d %H:%M:%S'),
                'validator': f"Validator {random.randint(1, 3)}"
            })
            
        return blocks
        
    def generate_mock_transactions(self):
        """Generate mock transactions"""
        transactions = []
        base_time = datetime.now()
        
        tx_types = ['TRANSFER', 'VERIFICATION', 'CREATION', 'UPDATE']
        from_addresses = ['Artisan Workshop', 'Quality Control', 'Regional Hub', 'Main Distribution']
        to_addresses = ['Regional Hub', 'Main Distribution', 'Retail Store', 'Customer']
        
        for i in range(50):
            timestamp = base_time - timedelta(minutes=i*2)
            
            # Generate transaction hash
            tx_data = f"tx_{i}_{timestamp.isoformat()}"
            tx_hash = hashlib.sha256(tx_data.encode()).hexdigest()
            
            transactions.append({
                'hash': tx_hash,
                'block_number': 15423 - (i // 10),
                'type': random.choice(tx_types),
                'from': random.choice(from_addresses),
                'to': random.choice(to_addresses),
                'timestamp': timestamp.strftime('%Y-%m-%d %H:%M:%S')
            })
            
        return transactions
        
    def generate_mock_products(self):
        """Generate mock tracked products"""
        products = []
        
        product_names = [
            'Kashmir Pashmina Shawl',
            'Walnut Wood Box',
            'Embroidered Suit',
            'Paper Mache Box',
            'Copper Vase',
            'Hand-woven Carpet'
        ]
        
        statuses = ['manufactured', 'in_transit', 'delivered', 'quality_check']
        
        for i, name in enumerate(product_names):
            products.append({
                'product_id': f'AK-2024-{name[:4].upper()}-{i+1:03d}',
                'name': name,
                'status': random.choice(statuses),
                'transaction_count': random.randint(2, 8),
                'last_updated': (datetime.now() - timedelta(hours=random.randint(1, 24))).strftime('%Y-%m-%d %H:%M')
            })
            
        return products
        
    def get_network_statistics(self):
        """Get network statistics"""
        return {
            'total_blocks': 15423,
            'total_transactions': 48291,
            'tracked_products': 1247,
            'active_nodes': 12
        }
        
    def update_network_stats(self):
        """Update network statistics panel"""
        # Clear existing statistics
        for widget in self.winfo_children():
            if isinstance(widget, ttk.LabelFrame) and "Network Statistics" in str(widget.winfo_children()):
                widget.destroy()
                
        # Recreate statistics panel
        self.create_network_stats()
        
    def search_blockchain(self, event=None):
        """Search blockchain for block, transaction, or product"""
        search_term = self.search_var.get().strip()
        
        if not search_term:
            return
            
        # Determine search type
        if search_term.startswith('0x'):
            # It's a hash
            self.search_hash(search_term)
        elif search_term.startswith('AK-'):
            # It's a product ID
            self.search_product(search_term)
        elif search_term.isdigit():
            # It's a block number
            self.search_block_number(int(search_term))
        else:
            messagebox.showinfo("Search", "Please enter a valid block number, transaction hash, or product ID")
            
    def search_hash(self, hash_value):
        """Search for hash"""
        # Search in blocks
        for item in self.blocks_tree.get_children():
            values = self.blocks_tree.item(item)['values']
            if hash_value.lower() in values[1].lower():
                self.blocks_tree.selection_set(item)
                self.blocks_tree.see(item)
                self.notebook.select(0)  # Switch to blocks tab
                messagebox.showinfo("Found", f"Block found: {values[0]}")
                return
                
        # Search in transactions
        for item in self.transactions_tree.get_children():
            values = self.transactions_tree.item(item)['values']
            if hash_value.lower() in values[0].lower():
                self.transactions_tree.selection_set(item)
                self.transactions_tree.see(item)
                self.notebook.select(1)  # Switch to transactions tab
                messagebox.showinfo("Found", f"Transaction found in block: {values[1]}")
                return
                
        messagebox.showinfo("Not Found", f"No results found for hash: {hash_value}")
        
    def search_product(self, product_id):
        """Search for product ID"""
        for item in self.products_tree.get_children():
            values = self.products_tree.item(item)['values']
            if product_id.upper() in values[0].upper():
                self.products_tree.selection_set(item)
                self.products_tree.see(item)
                self.notebook.select(2)  # Switch to products tab
                messagebox.showinfo("Found", f"Product found: {values[1]}")
                return
                
        messagebox.showinfo("Not Found", f"No results found for product ID: {product_id}")
        
    def search_block_number(self, block_number):
        """Search for block number"""
        for item in self.blocks_tree.get_children():
            values = self.blocks_tree.item(item)['values']
            if values[0] == block_number:
                self.blocks_tree.selection_set(item)
                self.blocks_tree.see(item)
                self.notebook.select(0)  # Switch to blocks tab
                messagebox.showinfo("Found", f"Block found: {values[0]}")
                return
                
        messagebox.showinfo("Not Found", f"No results found for block number: {block_number}")
        
    def on_block_select(self, event):
        """Handle block selection"""
        selection = self.blocks_tree.selection()
        if selection:
            item = self.blocks_tree.item(selection[0])
            block_number = item['values'][0]
            # TODO: Show block details
            pass
            
    def on_block_double_click(self, event):
        """Handle block double-click"""
        self.show_block_details()
        
    def on_transaction_select(self, event):
        """Handle transaction selection"""
        selection = self.transactions_tree.selection()
        if selection:
            item = self.transactions_tree.item(selection[0])
            tx_hash = item['values'][0]
            # TODO: Show transaction details
            pass
            
    def on_transaction_double_click(self, event):
        """Handle transaction double-click"""
        self.show_transaction_details()
        
    def on_product_select(self, event):
        """Handle product selection"""
        selection = self.products_tree.selection()
        if selection:
            item = self.products_tree.item(selection[0])
            product_id = item['values'][0]
            # TODO: Show product details
            pass
            
    def on_product_double_click(self, event):
        """Handle product double-click"""
        self.show_product_details()
        
    def show_block_details(self):
        """Show block details dialog"""
        selection = self.blocks_tree.selection()
        if not selection:
            return
            
        item = self.blocks_tree.item(selection[0])
        block_number = item['values'][0]
        
        dialog = BlockDetailsDialog(self, block_number)
        self.wait_window(dialog)
        
    def show_transaction_details(self):
        """Show transaction details dialog"""
        selection = self.transactions_tree.selection()
        if not selection:
            return
            
        item = self.transactions_tree.item(selection[0])
        tx_hash = item['values'][0]
        
        dialog = TransactionDetailsDialog(self, tx_hash)
        self.wait_window(dialog)
        
    def show_product_details(self):
        """Show product details dialog"""
        selection = self.products_tree.selection()
        if not selection:
            return
            
        item = self.products_tree.item(selection[0])
        product_id = item['values'][0]
        
        dialog = ProductBlockchainDetailsDialog(self, product_id)
        self.wait_window(dialog)

class BlockDetailsDialog(tk.Toplevel):
    """Dialog for showing block details"""
    
    def __init__(self, parent, block_number):
        super().__init__(parent)
        self.block_number = block_number
        self.title(f"Block Details: {block_number}")
        self.geometry("600x500")
        self.resizable(False, False)
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the dialog UI"""
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text=f"Block #{self.block_number}", style='Heading.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Block details
        details_frame = ttk.LabelFrame(main_frame, text="Block Information", padding=10)
        details_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Generate mock block details
        block_data = self.generate_block_details()
        
        details = [
            ("Block Number:", block_data['number']),
            ("Block Hash:", block_data['hash']),
            ("Previous Hash:", block_data['previous_hash']),
            ("Transactions:", str(block_data['transaction_count'])),
            ("Timestamp:", block_data['timestamp']),
            ("Validator:", block_data['validator']),
            ("Size:", f"{block_data['size']} bytes"),
            ("Difficulty:", str(block_data['difficulty']))
        ]
        
        for label_text, value in details:
            frame = ttk.Frame(details_frame)
            frame.pack(fill=tk.X, pady=2)
            
            label = ttk.Label(frame, text=label_text, width=15)
            label.pack(side=tk.LEFT)
            
            if label_text.endswith(":"):
                # Hash field - use monospace font
                value_label = ttk.Label(frame, text=value, font=('Courier', 9))
            else:
                value_label = ttk.Label(frame, text=value)
                
            value_label.pack(side=tk.LEFT, padx=(10, 0))
        
        # Transactions list
        tx_frame = ttk.LabelFrame(main_frame, text="Transactions", padding=10)
        tx_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create transactions list
        columns = ('Hash', 'Type', 'From', 'To')
        tx_tree = ttk.Treeview(tx_frame, columns=columns, show='headings', height=8)
        
        for col in columns:
            tx_tree.heading(col, text=col)
            tx_tree.column(col, width=120)
        
        # Add mock transactions
        for tx in block_data['transactions']:
            tx_tree.insert('', tk.END, values=(
                tx['hash'][:15] + '...',
                tx['type'],
                tx['from'][:12] + '...',
                tx['to'][:12] + '...'
            ))
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(tx_frame, orient=tk.VERTICAL, command=tx_tree.yview)
        tx_tree.configure(yscrollcommand=scrollbar.set)
        
        tx_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Close button
        close_button = ttk.Button(main_frame, text="Close", command=self.destroy)
        close_button.pack(pady=(10, 0))
        
    def generate_block_details(self):
        """Generate mock block details"""
        import hashlib
        from datetime import datetime, timedelta
        
        block_data = f"block_{self.block_number}_{datetime.now().isoformat()}"
        block_hash = hashlib.sha256(block_data.encode()).hexdigest()
        previous_hash = hashlib.sha256(f"previous_{self.block_number-1}".encode()).hexdigest()
        
        # Generate mock transactions
        transactions = []
        for i in range(random.randint(5, 15)):
            tx_data = f"tx_{self.block_number}_{i}"
            tx_hash = hashlib.sha256(tx_data.encode()).hexdigest()
            
            transactions.append({
                'hash': tx_hash,
                'type': random.choice(['TRANSFER', 'VERIFICATION', 'CREATION']),
                'from': f"Address_{random.randint(1000, 9999)}",
                'to': f"Address_{random.randint(1000, 9999)}"
            })
        
        return {
            'number': self.block_number,
            'hash': block_hash,
            'previous_hash': previous_hash,
            'transaction_count': len(transactions),
            'timestamp': (datetime.now() - timedelta(minutes=random.randint(1, 60))).strftime('%Y-%m-%d %H:%M:%S'),
            'validator': f"Validator {random.randint(1, 3)}",
            'size': random.randint(1000, 5000),
            'difficulty': random.randint(1000, 9999),
            'transactions': transactions
        }

class TransactionDetailsDialog(tk.Toplevel):
    """Dialog for showing transaction details"""
    
    def __init__(self, parent, tx_hash):
        super().__init__(parent)
        self.tx_hash = tx_hash
        self.title(f"Transaction Details: {tx_hash[:20]}...")
        self.geometry("600x400")
        self.resizable(False, False)
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the dialog UI"""
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Transaction Details", style='Heading.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Transaction details
        details_frame = ttk.LabelFrame(main_frame, text="Transaction Information", padding=10)
        details_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Generate mock transaction details
        tx_data = self.generate_transaction_details()
        
        details = [
            ("Transaction Hash:", tx_data['hash']),
            ("Block Number:", str(tx_data['block_number'])),
            ("Type:", tx_data['type']),
            ("From:", tx_data['from']),
            ("To:", tx_data['to']),
            ("Amount:", f"₹{tx_data['amount']}" if tx_data['amount'] else "N/A"),
            ("Timestamp:", tx_data['timestamp']),
            ("Status:", tx_data['status']),
            ("Gas Used:", str(tx_data['gas_used']))
        ]
        
        for label_text, value in details:
            frame = ttk.Frame(details_frame)
            frame.pack(fill=tk.X, pady=2)
            
            label = ttk.Label(frame, text=label_text, width=15)
            label.pack(side=tk.LEFT)
            
            if "Hash" in label_text:
                value_label = ttk.Label(frame, text=value, font=('Courier', 9))
            else:
                value_label = ttk.Label(frame, text=value)
                
            value_label.pack(side=tk.LEFT, padx=(10, 0))
        
        # Close button
        close_button = ttk.Button(main_frame, text="Close", command=self.destroy)
        close_button.pack(pady=(10, 0))
        
    def generate_transaction_details(self):
        """Generate mock transaction details"""
        import hashlib
        from datetime import datetime, timedelta
        
        full_hash = self.tx_hash + hashlib.sha256(self.tx_hash.encode()).hexdigest()
        
        return {
            'hash': full_hash,
            'block_number': random.randint(15400, 15423),
            'type': random.choice(['TRANSFER', 'VERIFICATION', 'CREATION', 'UPDATE']),
            'from': f"0x{hashlib.sha256(f'from_{random.randint(1000, 9999)}'.encode()).hexdigest()[:40]}",
            'to': f"0x{hashlib.sha256(f'to_{random.randint(1000, 9999)}'.encode()).hexdigest()[:40]}",
            'amount': random.randint(100, 10000) if random.random() > 0.5 else None,
            'timestamp': (datetime.now() - timedelta(minutes=random.randint(1, 60))).strftime('%Y-%m-%d %H:%M:%S'),
            'status': 'Confirmed',
            'gas_used': random.randint(21000, 100000)
        }

class ProductBlockchainDetailsDialog(tk.Toplevel):
    """Dialog for showing product blockchain details"""
    
    def __init__(self, parent, product_id):
        super().__init__(parent)
        self.product_id = product_id
        self.title(f"Product Blockchain Details: {product_id}")
        self.geometry("700x600")
        self.resizable(False, False)
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the dialog UI"""
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text=f"Product: {self.product_id}", style='Heading.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Product info
        info_frame = ttk.LabelFrame(main_frame, text="Product Information", padding=10)
        info_frame.pack(fill=tk.X, pady=(0, 10))
        
        product_info = {
            'Name': 'Kashmir Pashmina Shawl',
            'Category': 'Textiles',
            'Status': 'in_transit',
            'Artisan': 'Mohammad Yousuf',
            'Created': '2024-01-15 10:30:00'
        }
        
        for label_text, value in product_info.items():
            frame = ttk.Frame(info_frame)
            frame.pack(fill=tk.X, pady=2)
            
            label = ttk.Label(frame, text=f"{label_text}:", width=12)
            label.pack(side=tk.LEFT)
            
            value_label = ttk.Label(frame, text=value)
            value_label.pack(side=tk.LEFT, padx=(10, 0))
        
        # Blockchain transactions
        tx_frame = ttk.LabelFrame(main_frame, text="Blockchain Transactions", padding=10)
        tx_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create transactions list
        columns = ('Tx Hash', 'Type', 'Location', 'Timestamp')
        tx_tree = ttk.Treeview(tx_frame, columns=columns, show='headings', height=10)
        
        for col in columns:
            tx_tree.heading(col, text=col)
            tx_tree.column(col, width=150)
        
        # Add mock transactions
        transactions = [
            {
                'hash': hashlib.sha256(f"creation_{self.product_id}".encode()).hexdigest(),
                'type': 'CREATION',
                'location': 'Srinagar Workshop',
                'timestamp': '2024-01-15 10:30:00'
            },
            {
                'hash': hashlib.sha256(f"quality_{self.product_id}".encode()).hexdigest(),
                'type': 'VERIFICATION',
                'location': 'Quality Control',
                'timestamp': '2024-01-15 14:20:00'
            },
            {
                'hash': hashlib.sha256(f"transfer_{self.product_id}".encode()).hexdigest(),
                'type': 'TRANSFER',
                'location': 'Regional Distribution',
                'timestamp': '2024-01-16 09:15:00'
            }
        ]
        
        for tx in transactions:
            tx_tree.insert('', tk.END, values=(
                tx['hash'][:20] + '...',
                tx['type'],
                tx['location'],
                tx['timestamp']
            ))
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(tx_frame, orient=tk.VERTICAL, command=tx_tree.yview)
        tx_tree.configure(yscrollcommand=scrollbar.set)
        
        tx_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Verification status
        status_frame = ttk.Frame(main_frame)
        status_frame.pack(fill=tk.X, pady=(10, 0))
        
        status_label = ttk.Label(status_frame, text="✅ Blockchain Verified", font=('Arial', 12, 'bold'), foreground='green')
        status_label.pack()
        
        # Close button
        close_button = ttk.Button(main_frame, text="Close", command=self.destroy)
        close_button.pack(pady=(10, 0))