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


if __name__ == "__main__":
    app = InvoiceApp()
    app.mainloop()