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

if __name__ == "__main__":
    app = InvoiceApp()
    app.mainloop()