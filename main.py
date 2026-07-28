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
if __name__ == "__main__":
    app = InvoiceApp()
    app.mainloop()