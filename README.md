# Intelligent POS Suite 

A Python-based desktop Point of Sale (POS) utility built with a focus on local database synchronization, defensive input validation, and automated PDF invoice generation. 

## Core Features
*   **Dynamic Data Persistence:** Reads from and writes directly to a local CSV database, maintaining live memory buffers for active transactions.
*   **Defensive Inventory Management:** Intercepts out-of-stock or over-limit cart transactions before they can process, preventing database corruption.
*   **Automatic Schema Migration:** Detects legacy database structures missing critical columns (like `Stock`) and automatically safely patches the file headers without crashing.
*   **Enterprise PDF Generation:** Compiles transaction metadata into dynamically formatted, printable PDF ledger receipts using `FPDF`.
*   **Analytics Dashboard:** Calculates active database statistics to monitor SKU health and critical low-stock alerts.

## Tech Stack
*   **Language:** Python 3
*   **UI/UX:** `customtkinter`, `tkinter` (Native OS integration)
*   **Data Processing:** `csv`, `os`
*   **Output Engine:** `fpdf`

## How to Run Locally

1. Clone the repository:
   ```bash
   git clone [https://github.com/TanishChahal/intelligent-pos-suite.git](https://github.com/TanishChahal/intelligent-pos-suite.git)
   ```
2. Navigate to the project folder:
   ```bash
   cd intelligent-pos-suite
   ```
3. Install the required dependencies:
   ```bash
   pip install customtkinter fpdf
   ```
4. Run the application:
   ```bash
   python main.py
   ```
*(Note: Ensure your terminal is running from the root directory so the script can correctly locate the pre-bundled `Sundar Lal Mega Mart` database folder).*
