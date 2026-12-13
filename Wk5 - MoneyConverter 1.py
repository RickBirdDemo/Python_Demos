import tkinter as tk
from tkinter import ttk, messagebox
import urllib.request
import json

class MoneyConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Money Converter - Live Exchange Rates")
        self.root.geometry("480x520")
        self.root.resizable(False, False)
        self.root.configure(bg="#f8fafc")

        # Cache exchange rates
        self.rates = {}
        self.base_currency = "USD"

        self.setup_ui()
        self.fetch_rates()

    def setup_ui(self):
        # Header Frame
        header = tk.Frame(self.root, bg="#1e293b")
        header.pack(fill="x")

        title_label = tk.Label(
            header, 
            text="💵 Money Converter", 
            font=("Helvetica", 18, "bold"), 
            fg="#ffffff", 
            bg="#1e293b"
        )
        title_label.pack(pady=(15, 0))

        subtitle_label = tk.Label(
            header, 
            text="Convert currencies using live exchange rates", 
            font=("Helvetica", 9), 
            fg="#94a3b8", 
            bg="#1e293b"
        )
        subtitle_label.pack(pady=(2, 15))

        # Main Container
        main_frame = tk.Frame(self.root, bg="#f8fafc", padx=25, pady=20)
        main_frame.pack(fill="both", expand=True)

        # Amount Input
        tk.Label(main_frame, text="Amount to Convert:", font=("Helvetica", 11, "bold"), bg="#f8fafc", fg="#334155").pack(anchor="w", pady=(0, 5))
        
        self.amount_entry = tk.Entry(main_frame, font=("Helvetica", 14), bd=1, relief="solid")
        self.amount_entry.pack(fill="x", ipady=6, pady=(0, 15))
        self.amount_entry.insert(0, "100")

        # Currency Selection Frame
        curr_frame = tk.Frame(main_frame, bg="#f8fafc")
        curr_frame.pack(fill="x", pady=(0, 15))

        # From Currency
        from_frame = tk.Frame(curr_frame, bg="#f8fafc")
        from_frame.pack(side="left", expand=True, fill="x", padx=(0, 5))
        tk.Label(from_frame, text="From Currency:", font=("Helvetica", 10, "bold"), bg="#f8fafc", fg="#475569").pack(anchor="w")
        
        self.from_curr = ttk.Combobox(from_frame, values=["USD", "EUR", "MXN", "GBP", "CAD", "JPY", "AUD", "BRL", "COP", "INR"], state="readonly", font=("Helvetica", 11))
        self.from_curr.set("USD")
        self.from_curr.pack(fill="x", ipady=4, pady=(5, 0))

        # Swap Button
        swap_btn = tk.Button(curr_frame, text="⇄", font=("Helvetica", 12, "bold"), bg="#e2e8f0", fg="#1e293b", command=self.swap_currencies, width=3, relief="groove")
        swap_btn.pack(side="left", padx=5, pady=(20, 0))

        # To Currency
        to_frame = tk.Frame(curr_frame, bg="#f8fafc")
        to_frame.pack(side="left", expand=True, fill="x", padx=(5, 0))
        tk.Label(to_frame, text="To Currency:", font=("Helvetica", 10, "bold"), bg="#f8fafc", fg="#475569").pack(anchor="w")
        
        self.to_curr = ttk.Combobox(to_frame, values=["MXN", "EUR", "USD", "GBP", "CAD", "JPY", "AUD", "BRL", "COP", "INR"], state="readonly", font=("Helvetica", 11))
        self.to_curr.set("MXN")
        self.to_curr.pack(fill="x", ipady=4, pady=(5, 0))

        # Common Conversion Shortcut Buttons
        shortcuts_label = tk.Label(main_frame, text="Popular Shortcuts:", font=("Helvetica", 9, "bold"), bg="#f8fafc", fg="#64748b")
        shortcuts_label.pack(anchor="w", pady=(0, 5))

        shortcuts_frame = tk.Frame(main_frame, bg="#f8fafc")
        shortcuts_frame.pack(fill="x", pady=(0, 15))

        tk.Button(shortcuts_frame, text="USD ➔ MXN (Pesos)", font=("Helvetica", 9), bg="#dbeafe", fg="#1e40af", command=lambda: self.set_pair("USD", "MXN"), relief="flat").pack(side="left", padx=(0, 5))
        tk.Button(shortcuts_frame, text="USD ➔ EUR (Euros)", font=("Helvetica", 9), bg="#dbeafe", fg="#1e40af", command=lambda: self.set_pair("USD", "EUR"), relief="flat").pack(side="left", padx=5)
        tk.Button(shortcuts_frame, text="USD ➔ GBP", font=("Helvetica", 9), bg="#dbeafe", fg="#1e40af", command=lambda: self.set_pair("USD", "GBP"), relief="flat").pack(side="left", padx=5)

        # Convert Action Button
        convert_btn = tk.Button(
            main_frame, 
            text="START CONVERSION ➔", 
            font=("Helvetica", 12, "bold"), 
            bg="#2563eb", 
            fg="#ffffff", 
            activebackground="#1d4ed8", 
            activeforeground="#ffffff", 
            command=self.convert_currency, 
            relief="flat",
            cursor="hand2"
        )
        convert_btn.pack(fill="x", ipady=8, pady=(0, 20))

        # Result Display Area
        result_box = tk.Frame(main_frame, bg="#f0fdf4", bd=1, relief="solid")
        result_box.pack(fill="x", ipady=10)

        self.result_label = tk.Label(
            result_box, 
            text="Enter amount & click Convert", 
            font=("Helvetica", 16, "bold"), 
            fg="#166534", 
            bg="#f0fdf4"
        )
        self.result_label.pack(pady=5)

        self.rate_info_label = tk.Label(
            result_box, 
            text="Exchange rate status: Fetching live API...", 
            font=("Helvetica", 9), 
            fg="#15803d", 
            bg="#f0fdf4"
        )
        self.rate_info_label.pack()

    def fetch_rates(self):
        """Fetch current exchange rates from public API."""
        url = "https://open.er-api.com/v6/latest/USD"
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req) as response:
                data = json.loads(response.read().decode('utf-8'))
                if data.get("result") == "success":
                    self.rates = data.get("rates", {})
                    # Populate comboboxes with all available currency codes
                    currency_codes = sorted(list(self.rates.keys()))
                    self.from_curr['values'] = currency_codes
                    self.to_curr['values'] = currency_codes
                    self.rate_info_label.config(text=f"Live API Connected (Updated: {data.get('time_last_update_utc', 'Today')[:16]})")
                else:
                    self.use_fallback_rates()
        except Exception as e:
            self.use_fallback_rates()

    def use_fallback_rates(self):
        """Fallback exchange rates if internet/API fails."""
        self.rates = {
            "USD": 1.0, "MXN": 18.25, "EUR": 0.92, "GBP": 0.78, "CAD": 1.36,
            "JPY": 153.4, "AUD": 1.52, "BRL": 5.45, "COP": 3950.0, "INR": 83.5
        }
        self.rate_info_label.config(text="Using cached exchange rates")

    def swap_currencies(self):
        from_val = self.from_curr.get()
        to_val = self.to_curr.get()
        self.from_curr.set(to_val)
        self.to_curr.set(from_val)

    def set_pair(self, from_code, to_code):
        self.from_curr.set(from_code)
        self.to_curr.set(to_code)

    def convert_currency(self):
        raw_amount = self.amount_entry.get().strip()
        try:
            amount = float(raw_amount)
            if amount < 0:
                raise ValueError("Amount must be non-negative")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid numeric amount.")
            return

        from_c = self.from_curr.get()
        to_c = self.to_curr.get()

        if not self.rates or from_c not in self.rates or to_c not in self.rates:
            messagebox.showerror("Error", "Exchange rates not available for selected currencies.")
            return

        # Calculate rate relative to USD
        # rate_to_usd = rate[from] -> 1 USD = rate[from] from_c => 1 from_c = 1/rate[from] USD
        # 1 from_c in to_c = (1 / rates[from_c]) * rates[to_c]
        rate = (1 / self.rates[from_c]) * self.rates[to_c]
        converted = amount * rate

        # Display result
        self.result_label.config(text=f"{amount:,.2f} {from_c} = {converted:,.2f} {to_c}")
        self.rate_info_label.config(text=f"1 {from_c} = {rate:.4f} {to_c}")

if __name__ == "__main__":
    root = tk.Tk()
    app = MoneyConverterApp(root)
    root.mainloop()
