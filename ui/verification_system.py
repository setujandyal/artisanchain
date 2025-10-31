"""
Product Verification System Interface
For verifying handicraft authenticity using blockchain
"""

import tkinter as tk
from tkinter import ttk, messagebox
import qrcode
from PIL import Image, ImageTk
import hashlib
from datetime import datetime

class VerificationSystem(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the verification system UI"""
        # Title
        title_label = ttk.Label(self, text="Product Verification", style='Title.TLabel')
        title_label.pack(pady=(0, 20))
        
        # Organization info
        org_frame = ttk.Frame(self)
        org_frame.pack(fill=tk.X, pady=(0, 10))
        
        org_label = ttk.Label(org_frame, text=f"Organization: {self.app.current_organization['name']}", 
                             style='Subheading.TLabel')
        org_label.pack(side=tk.LEFT)
        
        # Main content
        content_frame = ttk.Frame(self)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Left panel - Verification input
        left_frame = ttk.Frame(content_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        self.create_verification_panel(left_frame)
        
        # Right panel - Instructions
        right_frame = ttk.Frame(content_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        self.create_instructions_panel(right_frame)
        
    def create_verification_panel(self, parent):
        """Create verification input panel"""
        # Verification form
        verify_frame = ttk.LabelFrame(parent, text="Verify Product", padding=20)
        verify_frame.pack(fill=tk.BOTH, expand=True)
        
        # Input methods
        method_frame = ttk.Frame(verify_frame)
        method_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(method_frame, text="Verification Method:", font=('Arial', 12, 'bold')).pack(anchor=tk.W)
        
        # Product ID input
        id_frame = ttk.Frame(verify_frame)
        id_frame.pack(fill=tk.X, pady=(0, 15))
        
        ttk.Label(id_frame, text="Product ID:", width=15).pack(side=tk.LEFT)
        self.product_id_var = tk.StringVar()
        id_entry = ttk.Entry(id_frame, textvariable=self.product_id_var, font=('Arial', 12))
        id_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
        id_entry.bind('<Return>', lambda e: self.verify_product())
        
        # Buttons
        button_frame = ttk.Frame(verify_frame)
        button_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Button(button_frame, text="Verify Product", command=self.verify_product, style='Primary.TButton').pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Scan QR Code", command=self.scan_qr_code).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear", command=self.clear_input).pack(side=tk.LEFT, padx=5)
        
        # Sample products for testing
        sample_frame = ttk.LabelFrame(verify_frame, text="Sample Products for Testing", padding=10)
        sample_frame.pack(fill=tk.X, pady=(0, 20))
        
        sample_products = [
            "AK-2024-PSHM-001",
            "AK-2024-WOOD-023", 
            "AK-2024-TEXT-045"
        ]
        
        for product_id in sample_products:
            btn = ttk.Button(sample_frame, text=product_id, 
                           command=lambda pid=product_id: self.test_product(pid))
            btn.pack(side=tk.LEFT, padx=5)
        
        # Verification result
        self.result_frame = ttk.LabelFrame(verify_frame, text="Verification Result", padding=15)
        self.result_frame.pack(fill=tk.BOTH, expand=True)
        
        # Default result
        self.result_label = ttk.Label(self.result_frame, text="Enter a Product ID to verify", 
                                     font=('Arial', 12), foreground='gray')
        self.result_label.pack(pady=20)
        
    def create_instructions_panel(self, parent):
        """Create instructions panel"""
        # Instructions
        instructions_frame = ttk.LabelFrame(parent, text="How to Verify", padding=20)
        instructions_frame.pack(fill=tk.BOTH, expand=True)
        
        instructions = [
            "1. Find the QR code on your handicraft product",
            "2. Scan the QR code or enter the Product ID manually",
            "3. Click 'Verify Product' to check authenticity",
            "4. View the complete product journey and details"
        ]
        
        for instruction in instructions:
            label = ttk.Label(instructions_frame, text=instruction, font=('Arial', 11))
            label.pack(anchor=tk.W, pady=5)
        
        # Security features
        security_frame = ttk.LabelFrame(parent, text="Security Features", padding=20)
        security_frame.pack(fill=tk.X, pady=(20, 0))
        
        security_features = [
            "✓ Blockchain-verified authenticity",
            "✓ GPS-validated tracking",
            "✓ Tamper-proof records",
            "✓ Real-time verification",
            "✓ Complete supply chain transparency"
        ]
        
        for feature in security_features:
            label = ttk.Label(security_frame, text=feature, font=('Arial', 10))
            label.pack(anchor=tk.W, pady=3)
        
        # Benefits
        benefits_frame = ttk.LabelFrame(parent, text="Benefits", padding=20)
        benefits_frame.pack(fill=tk.X, pady=(20, 0))
        
        benefits = [
            "• Guaranteed product authenticity",
            "• Support for genuine artisans",
            "• Complete product journey tracking",
            "• Protection against counterfeit goods",
            "• Increased trust in handicraft industry"
        ]
        
        for benefit in benefits:
            label = ttk.Label(benefits_frame, text=benefit, font=('Arial', 10))
            label.pack(anchor=tk.W, pady=3)
            
    def verify_product(self):
        """Verify product authenticity"""
        product_id = self.product_id_var.get().strip()
        
        if not product_id:
            messagebox.showerror("Error", "Please enter a Product ID")
            return
            
        # Show loading state
        self.result_label.config(text="Verifying...", foreground='blue')
        self.update()
        
        # Simulate verification process
        self.after(2000, lambda: self.complete_verification(product_id))
        
    def complete_verification(self, product_id):
        """Complete product verification"""
        # Get product data
        product_data = self.get_product_data(product_id)
        
        if product_data:
            # Show successful verification
            self.show_verification_result(product_data)
        else:
            # Show failed verification
            self.show_verification_failed(product_id)
            
    def get_product_data(self, product_id):
        """Get product data from database or mock data"""
        # Mock product data
        mock_products = {
            "AK-2024-PSHM-001": {
                'product_id': 'AK-2024-PSHM-001',
                'name': 'Kashmir Pashmina Shawl',
                'description': 'Hand-woven pure pashmina shawl with traditional Kashmiri embroidery',
                'category': 'Textiles',
                'materials': '100% Pashmina Wool, Silk threads',
                'price': 15000,
                'artisan_name': 'Mohammad Yousuf',
                'artisan_region': 'Srinagar, Jammu & Kashmir',
                'artisan_specialty': 'Pashmina Weaving',
                'current_location': 'Jammu, Jammu & Kashmir',
                'status': 'In Transit',
                'created_at': '2024-01-15 10:30:00',
                'blockchain_hash': hashlib.sha256(product_id.encode()).hexdigest(),
                'journey': [
                    {
                        'location': 'Srinagar Workshop',
                        'timestamp': '2024-01-15 10:30:00',
                        'handler': 'Artisan Workshop'
                    },
                    {
                        'location': 'Quality Control',
                        'timestamp': '2024-01-15 14:20:00',
                        'handler': 'Quality Control Center'
                    },
                    {
                        'location': 'Jammu Distribution',
                        'timestamp': '2024-01-16 09:15:00',
                        'handler': 'Regional Distribution Center'
                    }
                ]
            },
            "AK-2024-WOOD-023": {
                'product_id': 'AK-2024-WOOD-023',
                'name': 'Walnut Wood Jewelry Box',
                'description': 'Hand-carved walnut wood box with intricate Kashmiri designs',
                'category': 'Woodwork',
                'materials': 'Walnut Wood, Brass fittings',
                'price': 8500,
                'artisan_name': 'Gulam Nabi',
                'artisan_region': 'Srinagar, Jammu & Kashmir',
                'artisan_specialty': 'Wood Carving',
                'current_location': 'Quality Control',
                'status': 'Quality Check',
                'created_at': '2024-01-14 09:15:00',
                'blockchain_hash': hashlib.sha256(product_id.encode()).hexdigest(),
                'journey': [
                    {
                        'location': 'Srinagar Workshop',
                        'timestamp': '2024-01-14 09:15:00',
                        'handler': 'Artisan Workshop'
                    },
                    {
                        'location': 'Quality Control',
                        'timestamp': '2024-01-14 16:45:00',
                        'handler': 'Quality Control Center'
                    }
                ]
            },
            "AK-2024-TEXT-045": {
                'product_id': 'AK-2024-TEXT-045',
                'name': 'Embroidered Suit',
                'description': 'Traditional Kashmiri embroidered suit with fine thread work',
                'category': 'Textiles',
                'materials': 'Silk, Cotton threads',
                'price': 12000,
                'artisan_name': 'Fatima Begum',
                'artisan_region': 'Anantnag, Jammu & Kashmir',
                'artisan_specialty': 'Embroidery',
                'current_location': 'New Delhi, India',
                'status': 'Delivered',
                'created_at': '2024-01-13 16:45:00',
                'blockchain_hash': hashlib.sha256(product_id.encode()).hexdigest(),
                'journey': [
                    {
                        'location': 'Anantnag Workshop',
                        'timestamp': '2024-01-13 16:45:00',
                        'handler': 'Artisan Workshop'
                    },
                    {
                        'location': 'Srinagar Hub',
                        'timestamp': '2024-01-14 11:30:00',
                        'handler': 'Regional Distribution Center'
                    },
                    {
                        'location': 'New Delhi',
                        'timestamp': '2024-01-16 14:20:00',
                        'handler': 'Main Distribution Hub'
                    }
                ]
            }
        }
        
        return mock_products.get(product_id)
        
    def show_verification_result(self, product_data):
        """Show successful verification result"""
        # Clear result frame
        for widget in self.result_frame.winfo_children():
            widget.destroy()
        
        # Success header
        success_frame = ttk.Frame(self.result_frame)
        success_frame.pack(fill=tk.X, pady=(0, 15))
        
        success_label = ttk.Label(success_frame, text="✅ VERIFICATION SUCCESSFUL", 
                                 font=('Arial', 14, 'bold'), foreground='green')
        success_label.pack()
        
        authentic_label = ttk.Label(success_frame, text="This is an authentic ArtisanChain product", 
                                  font=('Arial', 12), foreground='green')
        authentic_label.pack()
        
        # Create notebook for detailed information
        notebook = ttk.Notebook(self.result_frame)
        notebook.pack(fill=tk.BOTH, expand=True)
        
        # Product info tab
        product_tab = ttk.Frame(notebook)
        notebook.add(product_tab, text="Product Information")
        
        self.create_product_info_tab(product_tab, product_data)
        
        # Artisan info tab
        artisan_tab = ttk.Frame(notebook)
        notebook.add(artisan_tab, text="Artisan Information")
        
        self.create_artisan_info_tab(artisan_tab, product_data)
        
        # Journey tab
        journey_tab = ttk.Frame(notebook)
        notebook.add(journey_tab, text="Product Journey")
        
        self.create_journey_tab(journey_tab, product_data)
        
        # Blockchain tab
        blockchain_tab = ttk.Frame(notebook)
        notebook.add(blockchain_tab, text="Blockchain Verification")
        
        self.create_blockchain_tab(blockchain_tab, product_data)
        
    def create_product_info_tab(self, parent, product_data):
        """Create product information tab"""
        # Product details
        details_frame = ttk.Frame(parent, padding=10)
        details_frame.pack(fill=tk.BOTH, expand=True)
        
        details = [
            ("Product ID:", product_data['product_id']),
            ("Name:", product_data['name']),
            ("Category:", product_data['category']),
            ("Materials:", product_data['materials']),
            ("Price:", f"₹{product_data['price']:,}"),
            ("Status:", product_data['status'].replace('_', ' ').title()),
            ("Current Location:", product_data['current_location']),
            ("Created:", product_data['created_at'][:10])
        ]
        
        for label_text, value in details:
            frame = ttk.Frame(details_frame)
            frame.pack(fill=tk.X, pady=3)
            
            label = ttk.Label(frame, text=label_text, width=15)
            label.pack(side=tk.LEFT)
            
            value_label = ttk.Label(frame, text=value, font=('Arial', 10, 'bold'))
            value_label.pack(side=tk.LEFT, padx=(10, 0))
        
        # Description
        desc_frame = ttk.Frame(details_frame)
        desc_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Label(desc_frame, text="Description:", width=15).pack(side=tk.LEFT)
        desc_text = tk.Text(desc_frame, height=4, width=40, wrap=tk.WORD)
        desc_text.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
        desc_text.insert('1.0', product_data['description'])
        desc_text.config(state=tk.DISABLED)
        
    def create_artisan_info_tab(self, parent, product_data):
        """Create artisan information tab"""
        # Artisan details
        details_frame = ttk.Frame(parent, padding=10)
        details_frame.pack(fill=tk.BOTH, expand=True)
        
        details = [
            ("Artisan Name:", product_data['artisan_name']),
            ("Region:", product_data['artisan_region']),
            ("Specialty:", product_data['artisan_specialty'])
        ]
        
        for label_text, value in details:
            frame = ttk.Frame(details_frame)
            frame.pack(fill=tk.X, pady=5)
            
            label = ttk.Label(frame, text=label_text, width=15)
            label.pack(side=tk.LEFT)
            
            value_label = ttk.Label(frame, text=value, font=('Arial', 10, 'bold'))
            value_label.pack(side=tk.LEFT, padx=(10, 0))
        
        # Artisan verification badge
        badge_frame = ttk.Frame(details_frame)
        badge_frame.pack(fill=tk.X, pady=(20, 0))
        
        badge_label = ttk.Label(badge_frame, text="🏆 VERIFIED ARTISAN", 
                               font=('Arial', 12, 'bold'), foreground='orange')
        badge_label.pack()
        
        info_label = ttk.Label(badge_frame, text="This artisan is verified by ArtisanChain", 
                              font=('Arial', 10))
        info_label.pack()
        
    def create_journey_tab(self, parent, product_data):
        """Create product journey tab"""
        # Journey timeline
        journey_frame = ttk.Frame(parent, padding=10)
        journey_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(journey_frame, text="Product Journey", font=('Arial', 12, 'bold')).pack(anchor=tk.W, pady=(0, 10))
        
        # Create timeline
        for i, journey_point in enumerate(product_data['journey']):
            point_frame = ttk.Frame(journey_frame)
            point_frame.pack(fill=tk.X, pady=10)
            
            # Step number
            step_label = ttk.Label(point_frame, text=f"{i+1}", font=('Arial', 12, 'bold'),
                                 background='lightblue', width=3)
            step_label.pack(side=tk.LEFT, padx=(0, 10))
            
            # Journey details
            details_frame = ttk.Frame(point_frame)
            details_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
            
            location_label = ttk.Label(details_frame, text=journey_point['location'], 
                                     font=('Arial', 11, 'bold'))
            location_label.pack(anchor=tk.W)
            
            handler_label = ttk.Label(details_frame, text=f"Handler: {journey_point['handler']}")
            handler_label.pack(anchor=tk.W)
            
            time_label = ttk.Label(details_frame, text=f"Time: {journey_point['timestamp']}", 
                                  foreground='gray')
            time_label.pack(anchor=tk.W)
            
            # Separator
            if i < len(product_data['journey']) - 1:
                separator = ttk.Frame(journey_frame)
                separator.pack(fill=tk.X, pady=5)
                ttk.Separator(separator, orient=tk.HORIZONTAL).pack(fill=tk.X)
                
    def create_blockchain_tab(self, parent, product_data):
        """Create blockchain verification tab"""
        # Blockchain details
        details_frame = ttk.Frame(parent, padding=10)
        details_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(details_frame, text="Blockchain Verification", font=('Arial', 12, 'bold')).pack(anchor=tk.W, pady=(0, 10))
        
        # Verification status
        status_frame = ttk.Frame(details_frame)
        status_frame.pack(fill=tk.X, pady=(0, 15))
        
        status_label = ttk.Label(status_frame, text="✅ Verified on Blockchain", 
                               font=('Arial', 11, 'bold'), foreground='green')
        status_label.pack(anchor=tk.W)
        
        # Blockchain details
        details = [
            ("Block Hash:", product_data['blockchain_hash'][:20] + '...'),
            ("Verification Date:", product_data['created_at'][:10]),
            ("Transaction ID:", f"0x{hashlib.sha256(f'tx_{product_data['product_id']}'.encode()).hexdigest()[:20]}..."),
            ("Confirmations:", str(random.randint(10, 100))),
            ("Network:", "ArtisanChain Mainnet")
        ]
        
        for label_text, value in details:
            frame = ttk.Frame(details_frame)
            frame.pack(fill=tk.X, pady=3)
            
            label = ttk.Label(frame, text=label_text, width=15)
            label.pack(side=tk.LEFT)
            
            if "Hash" in label_text or "ID" in label_text:
                value_label = ttk.Label(frame, text=value, font=('Courier', 9))
            else:
                value_label = ttk.Label(frame, text=value)
                
            value_label.pack(side=tk.LEFT, padx=(10, 0))
        
        # View on blockchain button
        view_button = ttk.Button(details_frame, text="View on Blockchain Explorer", 
                               command=lambda: self.view_on_blockchain(product_data['blockchain_hash']))
        view_button.pack(pady=(15, 0))
        
    def show_verification_failed(self, product_id):
        """Show failed verification result"""
        # Clear result frame
        for widget in self.result_frame.winfo_children():
            widget.destroy()
        
        # Failure header
        failure_frame = ttk.Frame(self.result_frame)
        failure_frame.pack(fill=tk.X, pady=(0, 15))
        
        failure_label = ttk.Label(failure_frame, text="❌ VERIFICATION FAILED", 
                                 font=('Arial', 14, 'bold'), foreground='red')
        failure_label.pack()
        
        warning_label = ttk.Label(failure_frame, text=f"Product ID '{product_id}' not found in our database", 
                                  font=('Arial', 12), foreground='red')
        warning_label.pack()
        
        # Possible reasons
        reasons_frame = ttk.LabelFrame(self.result_frame, text="Possible Reasons", padding=10)
        reasons_frame.pack(fill=tk.X, pady=(0, 15))
        
        reasons = [
            "• Product ID is incorrect or mistyped",
            "• Product is not registered on ArtisanChain",
            "• Product might be counterfeit",
            "• QR code might be damaged or fake"
        ]
        
        for reason in reasons:
            label = ttk.Label(reasons_frame, text=reason, font=('Arial', 10))
            label.pack(anchor=tk.W, pady=2)
        
        # Actions
        actions_frame = ttk.Frame(self.result_frame)
        actions_frame.pack(fill=tk.X)
        
        ttk.Label(actions_frame, text="What to do:", font=('Arial', 10, 'bold')).pack(anchor=tk.W)
        ttk.Label(actions_frame, text="1. Double-check the Product ID", font=('Arial', 10)).pack(anchor=tk.W)
        ttk.Label(actions_frame, text="2. Contact the seller for verification", font=('Arial', 10)).pack(anchor=tk.W)
        ttk.Label(actions_frame, text="3. Report suspicious products to ArtisanChain", font=('Arial', 10)).pack(anchor=tk.W)
        
    def scan_qr_code(self):
        """Simulate QR code scanning"""
        messagebox.showinfo("QR Scanner", "QR Code Scanner\n\nThis feature would use your device camera to scan QR codes.\n\nFor demo purposes, please enter the Product ID manually.")
        
    def clear_input(self):
        """Clear input field"""
        self.product_id_var.set("")
        
        # Clear result frame
        for widget in self.result_frame.winfo_children():
            widget.destroy()
            
        self.result_label = ttk.Label(self.result_frame, text="Enter a Product ID to verify", 
                                     font=('Arial', 12), foreground='gray')
        self.result_label.pack(pady=20)
        
    def test_product(self, product_id):
        """Test with sample product ID"""
        self.product_id_var.set(product_id)
        self.verify_product()
        
    def view_on_blockchain(self, block_hash):
        """View transaction on blockchain explorer"""
        messagebox.showinfo("Blockchain Explorer", f"This would open the blockchain explorer to view:\n\nBlock Hash: {block_hash}\n\nIn a real implementation, this would open the blockchain explorer in a web browser.")

# Add missing import
import random