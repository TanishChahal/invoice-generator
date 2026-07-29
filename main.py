import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctxt
from fpdf import FPDF
import csv
import os
from datetime import datetime

ctxt.set_appearance_mode("dark")
ctxt.set_default_color_theme("green")

class InvoiceApp(ctxt.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Sundar Lal Mega Mart - Intelligent POS Suite")
        self.geometry("1000x750")
        self.minsize(900, 650)

        self.base_dir = "Sundar Lal Mega Mart"
        self.csv_path = os.path.join(self.base_dir, "products.csv")
        self.invoice_items = []
        self.gst_rate = 0.10  
        self.products_data = self.load_products_data(self.csv_path)
        self.create_layout()

    def load_products_data(self, filepath):
        products = {}
        try:
            if not os.path.exists(filepath):
                os.makedirs(self.base_dir, exist_ok=True)
                # Create a sample file if it doesn't exist yet for safety
                with open(filepath, mode='w', newline='', encoding='utf-8') as file:
                    writer = csv.writer(file)
                    writer.writerow(['Id', 'Product', 'Price', 'Stock'])
                    writer.writerow(['1', 'Parle-G 6-in-1 pack', '120.00', '50'])
                    writer.writerow(['23', 'Britannia FabBurbon large', '40.00', '12'])

            # Read file data
            rows = []
            has_stock_col = False
            with open(filepath, mode='r', newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                has_stock_col = 'Stock' in reader.fieldnames if reader.fieldnames else False
                for row in reader:
                    rows.append(row)

            # If 'Stock' column doesn't exist (legacy school file compatibility), add it dynamically
            if not has_stock_col:
                for row in rows:
                    row['Stock'] = '50'  # Assign a default buffer stock count
                with open(filepath, mode='w', newline='', encoding='utf-8') as file:
                    writer = csv.DictWriter(file, fieldnames=['Id', 'Product', 'Price', 'Stock'])
                    writer.writeheader()
                    writer.writerows(rows)

            # Map rows directly into active dictionary memory
            for row in rows:
                product_id = row['Id']
                products[product_id] = {
                    'name': row['Product'],
                    'price': float(row['Price']),
                    'stock': int(row['Stock'])
                }
            return products
        except Exception as e:
            messagebox.showerror("Database Error", f"Error initializing inventory database: {e}")
            return {}

    def save_products_data(self):
        """Persists the live state changes back to the core data files."""
        try:
            with open(self.csv_path, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.DictWriter(file, fieldnames=['Id', 'Product', 'Price', 'Stock'])
                writer.writeheader()
                for pid, details in self.products_data.items():
                    writer.writerow({
                        'Id': pid,
                        'Product': details['name'],
                        'Price': f"{details['price']:.2f}",
                        'Stock': str(details['stock'])
                    })
            
            #self.refresh_analytics_dashboard()
        except Exception as e:
            messagebox.showerror("Sync Error", f"Failed to save database updates: {e}")

    def create_layout(self):
            # Configure root structure grid rows
            self.grid_rowconfigure(0, weight=0)  # Brand Header Bar
            self.grid_rowconfigure(1, weight=1)  # Tabbed Workspace Control Box
            self.grid_columnconfigure(0, weight=1)
    
            # --- 1. BRAND HEADER BAR AREA ---
            header_frame = ctxt.CTkFrame(self, corner_radius=0, height=70)
            header_frame.grid(row=0, column=0, sticky="ew", padx=0, pady=0)
            header_frame.grid_columnconfigure(0, weight=1)
            header_frame.grid_columnconfigure(1, weight=0)
    
            title_label = ctxt.CTkLabel(header_frame, text="SUNDAR LAL MEGA MART", font=ctxt.CTkFont(family="Arial", size=24, weight="bold"))
            title_label.grid(row=0, column=0, padx=20, pady=15, sticky="w")
    
            # Stealth Mode Dynamic Appearance Mode Toggle
            self.theme_switch = ctxt.CTkSwitch(header_frame, text="Dark Mode", command=self.toggle_theme_mode)
            self.theme_switch.select()
            self.theme_switch.grid(row=0, column=1, padx=20, pady=15, sticky="e")
    
            # --- 2. THE TWIN-TAB APPLICATION VIEW ENGINE ---
            self.tab_view = ctxt.CTkTabview(self, segmented_button_selected_color="#2ECC71", segmented_button_selected_hover_color="#27AE60", segmented_button_unselected_hover_color="#27AE60")
            self.tab_view.grid(row=1, column=0, sticky="nsew", padx=15, pady=10)
            
            self.tab_view.add("POS Billing Terminal")
            self.tab_view.add("Inventory Analytics & Alerts")
    
            #self.setup_pos_tab_layout()
            #self.setup_analytics_tab_layout()
            #self.refresh_analytics_dashboard()
    def toggle_theme_mode(self):
            if self.theme_switch.get() == 1:
                ctxt.set_appearance_mode("dark")
            else:
                ctxt.set_appearance_mode("light")
    def setup_treeview_styles(self):
            style = ttk.Style()
            style.theme_use("default")
            style.configure("Treeview", background="#2C3E50", foreground="white", rowheight=28, fieldbackground="#2C3E50", borderwidth=0)
            style.map("Treeview", background=[("selected", "#2ECC71")])
            style.configure("Treeview.Heading", background="#1A252F", foreground="white", borderwidth=1, font=("Arial", 10, "bold"))
    def setup_pos_tab_layout(self):
            pos_tab = self.tab_view.tab("POS Billing Terminal")
            pos_tab.grid_columnconfigure(0, weight=3) # Terminal actions take up space
            pos_tab.grid_columnconfigure(1, weight=2) # Checkout panel variables
            pos_tab.grid_rowconfigure(0, weight=1)
    
            # Left Container Frame (Forms and Live Items Grid Layout)
            left_panel = ctxt.CTkFrame(pos_tab, fg_color="transparent")
            left_panel.grid(row=0, column=0, sticky="nsew", padx=10, pady=5)
            left_panel.grid_columnconfigure(0, weight=1)
            left_panel.grid_rowconfigure(0, weight=0) # Customer Frame
            left_panel.grid_rowconfigure(1, weight=0) # Item Input Frame
            left_panel.grid_rowconfigure(2, weight=1) # Interactive Data Grid Box
    
            # Customer Meta Form
            cust_frame = ctxt.CTkFrame(left_panel)
            cust_frame.grid(row=0, column=0, sticky="ew", padx=0, pady=5)
            cust_frame.grid_columnconfigure((0,1,2), weight=1)
    
            ctxt.CTkLabel(cust_frame, text="First Name", font=ctxt.CTkFont(size=12, weight="bold")).grid(row=0, column=0, padx=10, pady=(5,0), sticky="w")
            self.first_name_entry = ctxt.CTkEntry(cust_frame, placeholder_text="e.g. Jetha Lal")
            self.first_name_entry.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")
    
            ctxt.CTkLabel(cust_frame, text="Last Name", font=ctxt.CTkFont(size=12, weight="bold")).grid(row=0, column=1, padx=10, pady=(5,0), sticky="w")
            self.last_name_entry = ctxt.CTkEntry(cust_frame, placeholder_text="e.g. Gada")
            self.last_name_entry.grid(row=1, column=1, padx=10, pady=(0,10), sticky="ew")
    
            ctxt.CTkLabel(cust_frame, text="Contact No.", font=ctxt.CTkFont(size=12, weight="bold")).grid(row=0, column=2, padx=10, pady=(5,0), sticky="w")
            self.contact_no_entry = ctxt.CTkEntry(cust_frame, placeholder_text="10-digit number")
            self.contact_no_entry.grid(row=1, column=2, padx=10, pady=(0,10), sticky="ew")
    
            # Barcode Scanner / Manual Product Execution Frame
            prod_input_frame = ctxt.CTkFrame(left_panel)
            prod_input_frame.grid(row=1, column=0, sticky="ew", padx=0, pady=5)
            prod_input_frame.grid_columnconfigure(1, weight=1)
    
            ctxt.CTkLabel(prod_input_frame, text="Product ID Scan:", font=ctxt.CTkFont(size=12, weight="bold")).grid(row=0, column=0, padx=15, pady=10, sticky="w")
            self.product_id_entry = ctxt.CTkEntry(prod_input_frame, placeholder_text="Enter ID & Press Enter")
            self.product_id_entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
            self.product_id_entry.bind("<Return>", self.lookup_product)
    
            ctxt.CTkLabel(prod_input_frame, text="Qty:", font=ctxt.CTkFont(size=12, weight="bold")).grid(row=0, column=2, padx=10, pady=10, sticky="w")
            self.quantity_entry = ctxt.CTkEntry(prod_input_frame, width=60)
            self.quantity_entry.grid(row=0, column=3, padx=10, pady=10, sticky="w")
            self.quantity_entry.insert(0, "1")
    
            add_btn = ctxt.CTkButton(prod_input_frame, text="+ Add Item", command=self.add_product, fg_color="#2ECC71", hover_color="#27AE60", font=ctxt.CTkFont(weight="bold"))
            add_btn.grid(row=0, column=4, padx=15, pady=10, sticky="e")
    
            # Configured Modern Treeview Styling Layer to complement Dark Look
            self.setup_treeview_styles()
            
            self.tree = ttk.Treeview(left_panel, columns=("S.No", "Item Id", "Product", "Price", "Quantity", "Amount"), show="headings")
            self.tree.grid(row=2, column=0, pady=10, padx=0, sticky="nsew")
    
            # Define headers
            for col in ("S.No", "Item Id", "Product", "Price", "Quantity", "Amount"):
                self.tree.heading(col, text=col)
            self.tree.column("S.No", width=40, anchor="center")
            self.tree.column("Item Id", width=70, anchor="center")
            self.tree.column("Product", width=220, anchor="w")
            self.tree.column("Price", width=80, anchor="e")
            self.tree.column("Quantity", width=60, anchor="center")
            self.tree.column("Amount", width=90, anchor="e")
    
            # Right Checkout Control Panel Frame
            right_panel = ctxt.CTkFrame(pos_tab)
            right_panel.grid(row=0, column=1, sticky="nsew", padx=10, pady=5)
            right_panel.grid_columnconfigure(0, weight=1)
            right_panel.grid_rowconfigure(0, weight=1) # Space pusher
            right_panel.grid_rowconfigure(1, weight=0) # Calculations
            right_panel.grid_rowconfigure(2, weight=0) # Action button
    
            # Summary Breakdown Frame Block
            calc_box = ctxt.CTkFrame(right_panel, fg_color="transparent")
            calc_box.grid(row=1, column=0, padx=20, pady=20, sticky="ew")
            calc_box.grid_columnconfigure(0, weight=1)
            calc_box.grid_columnconfigure(1, weight=1)
    
            ctxt.CTkLabel(calc_box, text="Basket Subtotal:", font=ctxt.CTkFont(size=14)).grid(row=0, column=0, pady=5, sticky="w")
            self.subtotal_label = ctxt.CTkLabel(calc_box, text="INR 0.00", font=ctxt.CTkFont(size=14, weight="bold"))
            self.subtotal_label.grid(row=0, column=1, pady=5, sticky="e")
    
            ctxt.CTkLabel(calc_box, text=f"GST Validation ({int(self.gst_rate*100)}%):", font=ctxt.CTkFont(size=14)).grid(row=1, column=0, pady=5, sticky="w")
            self.gst_label = ctxt.CTkLabel(calc_box, text="INR 0.00", font=ctxt.CTkFont(size=14, weight="bold"))
            self.gst_label.grid(row=1, column=1, pady=5, sticky="e")
    
            # Visual Separator Line
            canvas_line = ctxt.CTkLabel(calc_box, text="—" * 30, text_color="gray")
            canvas_line.grid(row=2, column=0, columnspan=2, pady=5)
    
            ctxt.CTkLabel(calc_box, text="GRAND TOTAL:", font=ctxt.CTkFont(size=18, weight="bold")).grid(row=3, column=0, pady=10, sticky="w")
            self.final_total_label = ctxt.CTkLabel(calc_box, text="INR 0.00", font=ctxt.CTkFont(size=20, weight="bold"), text_color="#2ECC71")
            self.final_total_label.grid(row=3, column=1, pady=10, sticky="e")
    
            # Action Buttons
            self.generate_btn = ctxt.CTkButton(right_panel, text="🔒 Finalize & Print Invoice", command=self.generate_invoice_pdf, height=50, fg_color="#3498DB", hover_color="#2980B9", font=ctxt.CTkFont(size=16, weight="bold"))
            self.generate_btn.grid(row=2, column=0, padx=20, pady=(0, 20), sticky="ew")
    def lookup_product(self, event=None):
        product_id = self.product_id_entry.get().strip()
        if product_id in self.products_data:
            prod = self.products_data[product_id]
            messagebox.showinfo("Scanner Feed", f"Match Found:\n\nProduct: {prod['name']}\nPrice: ₹{prod['price']:.2f}\nCurrent Stock: {prod['stock']}")
        else:
            messagebox.showerror("Scanner Alert", "Product ID scan failure. Item missing in active registry database.")
    def add_product(self):
            product_id = self.product_id_entry.get().strip()
            quantity_str = self.quantity_entry.get().strip()

            if not product_id or not quantity_str:
                messagebox.showerror("Validation Error", "Incomplete fields. Please scan a valid product key ID.")
                return
            if not quantity_str.isdigit() or int(quantity_str) <= 0:
                messagebox.showerror("Validation Error", "Invalid item counts. Quantity parameters must be a positive integer value.")
                return

            qty = int(quantity_str)

            if product_id in self.products_data:
                item_info = self.products_data[product_id]
                available_stock = item_info['stock']

                # Real-World Safe Business Logic Constraint Checking
                if qty > available_stock:
                    messagebox.showerror("Inventory Stock Deficiency", f"Transaction block! Requested quantity [{qty}] exceeds available system database storage buffer balance ({available_stock} units left).")
                    return

                # Check if item already exists inside current running customer terminal checkout basket array
                for existing_item in self.invoice_items:
                    if existing_item['id'] == product_id:
                        if (existing_item['quantity'] + qty) > available_stock:
                            messagebox.showerror("Inventory Deficiency", "Aggregated basket item configurations exceed maximum store availability margins.")
                            return
                        existing_item['quantity'] += qty
                        existing_item['amount'] = existing_item['quantity'] * existing_item['price']
                        self.post_item_addition_refresh()
                        return

                # Append complete baseline transaction metrics mapping object values
                self.invoice_items.append({
                    'id': product_id,
                    'name': item_info['name'],
                    'price': item_info['price'],
                    'quantity': qty,
                    'amount': item_info['price'] * qty
                })
                self.post_item_addition_refresh()
            else:
                messagebox.showerror("Error", "Scanned identifier mapping missing from product index matrix files.")

    def post_item_addition_refresh(self):
        self.update_invoice_display()
        self.calculate_totals()
        self.product_id_entry.delete(0, tk.END)
        self.quantity_entry.delete(0, tk.END)
        self.quantity_entry.insert(0, "1")

    def update_invoice_display(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for i, item in enumerate(self.invoice_items):
            self.tree.insert("", "end", values=(i + 1, item['id'], item['name'], f"{item['price']:.2f}", item['quantity'], f"{item['amount']:.2f}"))

    def calculate_totals(self):
        subtotal = sum(item['amount'] for item in self.invoice_items)
        gst_amt = subtotal * self.gst_rate
        grand_total = subtotal + gst_amt

        self.subtotal_label.configure(text=f"INR {subtotal:.2f}")
        self.gst_label.configure(text=f"INR {gst_amt:.2f}")
        self.final_total_label.configure(text=f"INR {grand_total:.2f}")
if __name__ == "__main__":
    app = InvoiceApp()
    app.mainloop()