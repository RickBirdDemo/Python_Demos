"""
Money Converter — Python Tkinter GUI Application (Red Theme)
================================================================================
Built with Python's standard `tkinter` library and live public exchange rates.
Runs out-of-the-box on Python 3! (Optional: `pip install pillow` for JPG/PNG
scaling; also includes a built-in Tkinter Canvas illustration fallback so the
application always launches cleanly even without external packages).

Requirements fulfilled:
1. Uses the attached image (currency_banner.jpg) at the top of the GUI window.
2. Allows the user to enter a number as the amount to convert.
3. Allows the user to choose the conversion type (e.g., Dollars to Pesos).
4. Provides a red-themed button ("Start Conversion") to initiate the conversion.
5. Displays the converted amount with its currency type using current exchange
   rates from a public API (https://open.er-api.com/v6/latest/).
"""

import os
import json
import urllib.request
import urllib.error
import tkinter as tk
from tkinter import ttk, messagebox

# Optional Pillow import for high-resolution image resizing
try:
    from PIL import Image, ImageTk
    HAS_PILLOW = True
except ImportError:
    HAS_PILLOW = False

# Public Exchange Rate API (Free, no API key required)
PUBLIC_EXCHANGE_API = "https://open.er-api.com/v6/latest/{base}"

# Fallback exchange rates relative to USD if the computer is offline
OFFLINE_USD_RATES = {
    "USD": 1.0,
    "MXN": 19.68,
    "PHP": 56.45,
    "COP": 4185.00,
    "ARS": 985.50,
    "CLP": 942.00,
    "EUR": 0.921,
    "GBP": 0.768,
    "CAD": 1.382,
    "JPY": 149.40,
}

# Conversion Types: (Display Label, Base Code, Target Code, Symbol, Currency Name)
CONVERSION_OPTIONS = [
    ("US Dollars to Mexican Pesos (USD -> MXN)", "USD", "MXN", "$", "Mexican Pesos"),
    ("Mexican Pesos to US Dollars (MXN -> USD)", "MXN", "USD", "$", "US Dollars"),
    ("US Dollars to Philippine Pesos (USD -> PHP)", "USD", "PHP", "₱", "Philippine Pesos"),
    ("Philippine Pesos to US Dollars (PHP -> USD)", "PHP", "USD", "$", "US Dollars"),
    ("US Dollars to Colombian Pesos (USD -> COP)", "USD", "COP", "$", "Colombian Pesos"),
    ("Colombian Pesos to US Dollars (COP -> USD)", "COP", "USD", "$", "US Dollars"),
    ("US Dollars to Argentine Pesos (USD -> ARS)", "USD", "ARS", "$", "Argentine Pesos"),
    ("US Dollars to Chilean Pesos (USD -> CLP)", "USD", "CLP", "$", "Chilean Pesos"),
    ("US Dollars to Euros (USD -> EUR)", "USD", "EUR", "€", "Euros"),
    ("Euros to US Dollars (EUR -> USD)", "EUR", "USD", "$", "US Dollars"),
    ("US Dollars to British Pounds (USD -> GBP)", "USD", "GBP", "£", "British Pounds"),
    ("US Dollars to Canadian Dollars (USD -> CAD)", "USD", "CAD", "CA$", "Canadian Dollars"),
    ("US Dollars to Japanese Yen (USD -> JPY)", "USD", "JPY", "¥", "Japanese Yen"),
]


class MoneyConverterGUI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Money Converter")
        self.root.geometry("500x610")
        self.root.resizable(False, False)
        self.root.configure(bg="#fff5f5")

        # Keep a reference to the image to prevent garbage collection
        self.banner_photo = None

        self._setup_styles()
        self._create_widgets()

    def _setup_styles(self):
        style = ttk.Style()
        if "clam" in style.theme_names():
            style.theme_use("clam")

        style.configure(
            "TCombobox",
            fieldbackground="#ffffff",
            background="#dc2626",
            foreground="#0f172a",
            arrowcolor="#ffffff",
            padding=8,
        )

    def _create_widgets(self):
        main_frame = tk.Frame(self.root, bg="#fff5f5", padx=24, pady=20)
        main_frame.pack(fill="both", expand=True)

        # ---------------------------------------------------------------------
        # 1. Attached Image Banner at the Top of the GUI
        # ---------------------------------------------------------------------
        self._load_header_image(main_frame)

        # Application Header Title
        header_label = tk.Label(
            main_frame,
            text="Money Converter",
            font=("Helvetica", 18, "bold"),
            bg="#fff5f5",
            fg="#7f1d1d",
            anchor="w",
        )
        header_label.pack(fill="x", pady=(12, 2))

        sub_label = tk.Label(
            main_frame,
            text="Real-Time Currency Exchange · Public API (open.er-api.com)",
            font=("Helvetica", 10),
            bg="#fff5f5",
            fg="#991b1b",
            anchor="w",
        )
        sub_label.pack(fill="x", pady=(0, 16))

        # ---------------------------------------------------------------------
        # 2. User Input: Amount to Convert
        # ---------------------------------------------------------------------
        amount_lbl = tk.Label(
            main_frame,
            text="Enter Amount to Convert:",
            font=("Helvetica", 11, "bold"),
            bg="#fff5f5",
            fg="#7f1d1d",
            anchor="w",
        )
        amount_lbl.pack(fill="x", pady=(0, 6))

        self.amount_var = tk.StringVar(value="250.00")
        self.amount_entry = tk.Entry(
            main_frame,
            textvariable=self.amount_var,
            font=("Courier", 15, "bold"),
            bg="#ffffff",
            fg="#0f172a",
            relief="solid",
            bd=1,
            highlightbackground="#fca5a5",
            highlightcolor="#dc2626",
            highlightthickness=1,
            insertbackground="#dc2626",
        )
        self.amount_entry.pack(fill="x", ipady=8, pady=(0, 16))
        self.amount_entry.bind("<Return>", lambda event: self.start_conversion())

        # ---------------------------------------------------------------------
        # 3. User Selection: Conversion Type (e.g., Dollars to Pesos)
        # ---------------------------------------------------------------------
        type_lbl = tk.Label(
            main_frame,
            text="Choose Conversion Type:",
            font=("Helvetica", 11, "bold"),
            bg="#fff5f5",
            fg="#7f1d1d",
            anchor="w",
        )
        type_lbl.pack(fill="x", pady=(0, 6))

        self.conversion_var = tk.StringVar()
        option_labels = [opt[0] for opt in CONVERSION_OPTIONS]
        self.conversion_dropdown = ttk.Combobox(
            main_frame,
            textvariable=self.conversion_var,
            values=option_labels,
            state="readonly",
            font=("Helvetica", 11),
        )
        self.conversion_dropdown.pack(fill="x", ipady=4, pady=(0, 20))
        self.conversion_dropdown.current(0)

        # ---------------------------------------------------------------------
        # 4. Button to Start Conversion (Red Theme)
        # ---------------------------------------------------------------------
        self.convert_btn = tk.Button(
            main_frame,
            text="Start Conversion",
            font=("Helvetica", 12, "bold"),
            bg="#dc2626",
            fg="#ffffff",
            activebackground="#b91c1c",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
            pady=11,
            command=self.start_conversion,
        )
        self.convert_btn.pack(fill="x", pady=(0, 20))

        # ---------------------------------------------------------------------
        # 5. Display Area for Converted Currency Amount & Live Exchange Rate
        # ---------------------------------------------------------------------
        result_box = tk.Frame(
            main_frame,
            bg="#ffffff",
            highlightbackground="#fecaca",
            highlightthickness=2,
            padx=16,
            pady=16,
        )
        result_box.pack(fill="both", expand=True)

        result_title = tk.Label(
            result_box,
            text="Converted Amount",
            font=("Helvetica", 10, "bold"),
            bg="#ffffff",
            fg="#991b1b",
        )
        result_title.pack(anchor="w")

        self.result_label = tk.Label(
            result_box,
            text="Press 'Start Conversion' to calculate",
            font=("Courier", 17, "bold"),
            bg="#ffffff",
            fg="#dc2626",
            anchor="w",
            pady=6,
        )
        self.result_label.pack(fill="x")

        self.rate_detail_label = tk.Label(
            result_box,
            text="Waiting for conversion...",
            font=("Helvetica", 10),
            bg="#ffffff",
            fg="#64748b",
            anchor="w",
        )
        self.rate_detail_label.pack(fill="x")

    def _load_header_image(self, parent: tk.Widget):
        """Loads the attached image file or draws a crisp vector red currency banner."""
        script_dir = os.path.dirname(os.path.abspath(__file__))
        candidate_files = [
            os.path.join(script_dir, "currency_banner.jpg"),
            os.path.join(script_dir, "currency_banner.jpg"),
            os.path.join(script_dir, "currency_banner.png"),
            "currency_banner.jpg",
        ]

        loaded_path = next((p for p in candidate_files if os.path.exists(p)), None)

        if loaded_path and HAS_PILLOW:
            try:
                img = Image.open(loaded_path)
                img = img.resize((452, 140), Image.Resampling.LANCZOS)
                self.banner_photo = ImageTk.PhotoImage(img)
                img_lbl = tk.Label(parent, image=self.banner_photo, bg="#fff5f5", bd=0)
                img_lbl.pack(fill="x")
                return
            except Exception:
                pass
        elif loaded_path and loaded_path.lower().endswith((".png", ".gif")):
            try:
                self.banner_photo = tk.PhotoImage(file=loaded_path)
                img_lbl = tk.Label(parent, image=self.banner_photo, bg="#fff5f5", bd=0)
                img_lbl.pack(fill="x")
                return
            except Exception:
                pass

        # Built-in Red Canvas Currency Graphic Fallback if image file isn't in folder yet
        canvas = tk.Canvas(
            parent, width=452, height=130, bg="#7f1d1d", highlightthickness=0
        )
        canvas.pack(fill="x")
        canvas.create_rectangle(16, 16, 436, 114, outline="#ef4444", width=1)
        canvas.create_oval(195, 30, 257, 92, fill="#dc2626", outline="#fca5a5", width=2)
        canvas.create_text(
            226, 61, text="$ ⇄ ₱", fill="#ffffff", font=("Helvetica", 15, "bold")
        )
        canvas.create_text(
            226,
            102,
            text="GLOBAL CURRENCY EXCHANGE",
            fill="#fecaca",
            font=("Helvetica", 9, "bold"),
        )

    def fetch_live_exchange_rate(self, base_code: str, target_code: str) -> tuple[float, str]:
        """Queries current exchange rates from a public API."""
        url = PUBLIC_EXCHANGE_API.format(base=base_code)
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": "PythonTkinterMoneyConverter/1.0"}
            )
            with urllib.request.urlopen(req, timeout=7) as response:
                payload = json.loads(response.read().decode("utf-8"))
                if payload.get("result") == "success" and "rates" in payload:
                    rate = float(payload["rates"][target_code])
                    last_updated = payload.get("time_last_update_utc", "Live API")
                    return rate, f"Live Rate ({last_updated[:16]})"
        except Exception:
            # Fallback calculation if network is unavailable
            base_usd = OFFLINE_USD_RATES.get(base_code, 1.0)
            target_usd = OFFLINE_USD_RATES.get(target_code, 1.0)
            fallback_rate = target_usd / base_usd
            return fallback_rate, "Cached Reference Rate (Offline Mode)"

        raise RuntimeError("Unable to retrieve exchange rate.")

    def start_conversion(self):
        """Validates user input, fetches the live rate, and displays the converted amount."""
        raw_value = self.amount_var.get().strip().replace(",", "").replace("$", "")
        if not raw_value:
            messagebox.showwarning("Missing Amount", "Please enter an amount to convert.")
            return

        try:
            amount = float(raw_value)
            if amount < 0:
                raise ValueError("Negative amount")
        except ValueError:
            messagebox.showerror(
                "Invalid Number",
                "Please enter a valid positive number (for example: 100 or 250.50).",
            )
            return

        # Identify chosen conversion type
        selected_label = self.conversion_var.get()
        chosen = next(
            (opt for opt in CONVERSION_OPTIONS if opt[0] == selected_label),
            CONVERSION_OPTIONS[0],
        )
        _, base_code, target_code, symbol, currency_name = chosen

        self.convert_btn.config(state="disabled", text="Converting...")
        self.root.update_idletasks()

        try:
            rate, source_label = self.fetch_live_exchange_rate(base_code, target_code)
            converted_total = amount * rate

            # Display formatted converted amount with currency symbol, code, and name
            self.result_label.config(
                text=f"{symbol}{converted_total:,.2f} {target_code} ({currency_name})",
                fg="#b91c1c",
            )
            self.rate_detail_label.config(
                text=f"{amount:,.2f} {base_code} × {rate:,.4f} = {symbol}{converted_total:,.2f} {target_code}  ·  {source_label}"
            )
        except Exception as err:
            messagebox.showerror("Conversion Error", str(err))
        finally:
            self.convert_btn.config(state="normal", text="Start Conversion")


if __name__ == "__main__":
    root = tk.Tk()
    app = MoneyConverterGUI(root)
    root.mainloop()
