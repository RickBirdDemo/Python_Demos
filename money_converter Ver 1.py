"""
CurrencyDesk — Python Tkinter Money Converter GUI
Uses live public exchange rates from https://open.er-api.com/v6/latest/{base}
Standard library only (tkinter, urllib.request, json, threading).
"""

import json
import threading
import tkinter as tk
from tkinter import ttk
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API_BASE_URL = "https://open.er-api.com/v6/latest/{base}"

CURRENCIES = {
    "USD": ("US Dollar", "$"),
    "MXN": ("Mexican Peso", "$"),
    "EUR": ("Euro", "€"),
    "GBP": ("British Pound", "£"),
    "JPY": ("Japanese Yen", "¥"),
    "CAD": ("Canadian Dollar", "CA$"),
    "AUD": ("Australian Dollar", "A$"),
    "CHF": ("Swiss Franc", "CHF "),
    "CNY": ("Chinese Yuan", "¥"),
    "INR": ("Indian Rupee", "₹"),
    "BRL": ("Brazilian Real", "R$"),
    "KRW": ("South Korean Won", "₩"),
    "ARS": ("Argentine Peso", "$"),
    "COP": ("Colombian Peso", "$"),
    "CLP": ("Chilean Peso", "$"),
    "PHP": ("Philippine Peso", "₱"),
    "SEK": ("Swedish Krona", "kr "),
    "NOK": ("Norwegian Krone", "kr "),
    "NZD": ("New Zealand Dollar", "NZ$"),
    "SGD": ("Singapore Dollar", "S$"),
}

CONVERSION_PRESETS = [
    ("Dollars to Pesos (USD -> MXN)", "USD", "MXN"),
    ("Dollars to Euros (USD -> EUR)", "USD", "EUR"),
    ("Dollars to Pounds (USD -> GBP)", "USD", "GBP"),
    ("Dollars to Yen (USD -> JPY)", "USD", "JPY"),
    ("Euros to Dollars (EUR -> USD)", "EUR", "USD"),
    ("Pesos to Dollars (MXN -> USD)", "MXN", "USD"),
    ("Custom Pair", None, None),
]


def fetch_exchange_rates(base_currency: str) -> dict:
    """Fetch live exchange rates for base_currency from the public API."""
    url = API_BASE_URL.format(base=base_currency.upper())
    request = Request(url, headers={"User-Agent": "CurrencyDesk-Python-GUI/1.0"})
    with urlopen(request, timeout=10) as response:
        payload = json.loads(response.read().decode("utf-8"))

    if payload.get("result") != "success" or "rates" not in payload:
        raise ValueError("Unexpected response from exchange rate service.")
    return payload


class MoneyConverterApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Money Converter")
        self.root.geometry("540x480")
        self.root.minsize(480, 440)
        self.root.configure(bg="#F8FAFC")

        self.rate_cache: dict[str, dict] = {}
        self.is_loading = False

        self._configure_styles()
        self._build_ui()

    def _configure_styles(self) -> None:
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("App.TFrame", background="#F8FAFC")
        style.configure("Card.TFrame", background="#FFFFFF")
        style.configure(
            "Title.TLabel",
            background="#F8FAFC",
            foreground="#0F172A",
            font=("TkDefaultFont", 16, "bold"),
        )
        style.configure(
            "Subtitle.TLabel",
            background="#F8FAFC",
            foreground="#475569",
            font=("TkDefaultFont", 10),
        )
        style.configure(
            "FieldLabel.TLabel",
            background="#FFFFFF",
            foreground="#334155",
            font=("TkDefaultFont", 10, "bold"),
        )
        style.configure(
            "Muted.TLabel",
            background="#FFFFFF",
            foreground="#64748B",
            font=("TkDefaultFont", 9),
        )
        style.configure(
            "ResultValue.TLabel",
            background="#F1F5F9",
            foreground="#0F172A",
            font=("TkDefaultFont", 20, "bold"),
        )
        style.configure(
            "ResultMeta.TLabel",
            background="#F1F5F9",
            foreground="#475569",
            font=("TkDefaultFont", 9),
        )
        style.configure(
            "Convert.TButton",
            background="#0F766E",
            foreground="#FFFFFF",
            font=("TkDefaultFont", 11, "bold"),
            padding=(16, 10),
            borderwidth=0,
        )
        style.map(
            "Convert.TButton",
            background=[("active", "#0D9488"), ("disabled", "#94A3B8")],
            foreground=[("disabled", "#F8FAFC")],
        )
        style.configure(
            "Secondary.TButton",
            background="#E2E8F0",
            foreground="#0F172A",
            font=("TkDefaultFont", 9, "bold"),
            padding=(10, 6),
            borderwidth=0,
        )

    def _build_ui(self) -> None:
        outer = ttk.Frame(self.root, style="App.TFrame", padding=24)
        outer.pack(fill="both", expand=True)

        ttk.Label(outer, text="Money Converter", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            outer,
            text="Convert amounts using live public exchange rates.",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(2, 16))

        card = tk.Frame(
            outer,
            bg="#FFFFFF",
            highlightbackground="#E2E8F0",
            highlightthickness=1,
            padx=20,
            pady=20,
        )
        card.pack(fill="both", expand=True)

        # Amount input
        ttk.Label(card, text="Amount to Convert", style="FieldLabel.TLabel").pack(
            anchor="w"
        )
        self.amount_var = tk.StringVar(value="100.00")
        self.amount_entry = ttk.Entry(
            card,
            textvariable=self.amount_var,
            font=("TkDefaultFont", 13),
        )
        self.amount_entry.pack(fill="x", pady=(6, 14))
        self.amount_entry.bind("<Return>", lambda _e: self.start_conversion())

        # Preset conversion type dropdown
        ttk.Label(card, text="Conversion Type", style="FieldLabel.TLabel").pack(
            anchor="w"
        )
        preset_labels = [item[0] for item in CONVERSION_PRESETS]
        self.preset_var = tk.StringVar(value=preset_labels[0])
        self.preset_combo = ttk.Combobox(
            card,
            textvariable=self.preset_var,
            values=preset_labels,
            state="readonly",
            font=("TkDefaultFont", 10),
        )
        self.preset_combo.pack(fill="x", pady=(6, 14))
        self.preset_combo.bind("<<ComboboxSelected>>", self._on_preset_selected)

        # From / Swap / To row
        currency_options = [f"{code} - {name}" for code, (name, _sym) in CURRENCIES.items()]
        pair_row = ttk.Frame(card, style="Card.TFrame")
        pair_row.pack(fill="x", pady=(0, 16))
        pair_row.columnconfigure(0, weight=1)
        pair_row.columnconfigure(2, weight=1)

        ttk.Label(pair_row, text="From", style="Muted.TLabel").grid(
            row=0, column=0, sticky="w"
        )
        ttk.Label(pair_row, text="To", style="Muted.TLabel").grid(
            row=0, column=2, sticky="w"
        )

        self.from_var = tk.StringVar(value="USD - US Dollar")
        self.from_combo = ttk.Combobox(
            pair_row,
            textvariable=self.from_var,
            values=currency_options,
            state="readonly",
            font=("TkDefaultFont", 10),
        )
        self.from_combo.grid(row=1, column=0, sticky="ew", pady=(4, 0))
        self.from_combo.bind("<<ComboboxSelected>>", lambda _e: self._sync_preset_label())

        self.swap_button = ttk.Button(
            pair_row,
            text="Swap",
            style="Secondary.TButton",
            command=self.swap_currencies,
        )
        self.swap_button.grid(row=1, column=1, padx=10, pady=(4, 0))

        self.to_var = tk.StringVar(value="MXN - Mexican Peso")
        self.to_combo = ttk.Combobox(
            pair_row,
            textvariable=self.to_var,
            values=currency_options,
            state="readonly",
            font=("TkDefaultFont", 10),
        )
        self.to_combo.grid(row=1, column=2, sticky="ew", pady=(4, 0))
        self.to_combo.bind("<<ComboboxSelected>>", lambda _e: self._sync_preset_label())

        # Start conversion button
        self.convert_button = ttk.Button(
            card,
            text="Convert",
            style="Convert.TButton",
            command=self.start_conversion,
        )
        self.convert_button.pack(fill="x", pady=(0, 16))

        # Result display box
        result_box = tk.Frame(
            card,
            bg="#F1F5F9",
            highlightbackground="#E2E8F0",
            highlightthickness=1,
            padx=16,
            pady=14,
        )
        result_box.pack(fill="x")

        self.result_var = tk.StringVar(value="Enter an amount and press Convert")
        self.result_label = ttk.Label(
            result_box,
            textvariable=self.result_var,
            style="ResultValue.TLabel",
            wraplength=440,
        )
        self.result_label.pack(anchor="w")

        self.meta_var = tk.StringVar(
            value="Rates fetched live from open.er-api.com on conversion."
        )
        self.meta_label = ttk.Label(
            result_box,
            textvariable=self.meta_var,
            style="ResultMeta.TLabel",
            wraplength=440,
        )
        self.meta_label.pack(anchor="w", pady=(6, 0))

        self.error_var = tk.StringVar(value="")
        self.error_label = tk.Label(
            card,
            textvariable=self.error_var,
            bg="#FFFFFF",
            fg="#DC2626",
            font=("TkDefaultFont", 9),
            anchor="w",
            wraplength=440,
        )
        self.error_label.pack(fill="x", pady=(10, 0))

    @staticmethod
    def _extract_code(combo_value: str) -> str:
        return combo_value.split(" - ")[0].strip().upper()

    def _find_option(self, code: str) -> str:
        name, _sym = CURRENCIES[code]
        return f"{code} - {name}"

    def _on_preset_selected(self, _event=None) -> None:
        selected = self.preset_var.get()
        for label, src, dst in CONVERSION_PRESETS:
            if label == selected and src and dst:
                self.from_var.set(self._find_option(src))
                self.to_var.set(self._find_option(dst))
                break

    def _sync_preset_label(self) -> None:
        src = self._extract_code(self.from_var.get())
        dst = self._extract_code(self.to_var.get())
        for label, p_src, p_dst in CONVERSION_PRESETS:
            if p_src == src and p_dst == dst:
                self.preset_var.set(label)
                return
        self.preset_var.set("Custom Pair")

    def swap_currencies(self) -> None:
        current_from = self.from_var.get()
        current_to = self.to_var.get()
        self.from_var.set(current_to)
        self.to_var.set(current_from)
        self._sync_preset_label()

    def start_conversion(self) -> None:
        if self.is_loading:
            return

        raw_amount = self.amount_var.get().replace(",", "").strip()
        if not raw_amount:
            self.error_var.set("Please enter an amount to convert.")
            return

        try:
            amount = float(raw_amount)
        except ValueError:
            self.error_var.set("Invalid number. Please enter digits (e.g., 100 or 42.50).")
            return

        if amount < 0:
            self.error_var.set("Please enter a non-negative amount.")
            return

        from_code = self._extract_code(self.from_var.get())
        to_code = self._extract_code(self.to_var.get())

        self.error_var.set("")
        self.is_loading = True
        self.convert_button.configure(state="disabled", text="Fetching Rate...")

        worker = threading.Thread(
            target=self._perform_conversion_worker,
            args=(amount, from_code, to_code),
            daemon=True,
        )
        worker.start()

    def _perform_conversion_worker(
        self, amount: float, from_code: str, to_code: str
    ) -> None:
        try:
            payload = fetch_exchange_rates(from_code)
            rates = payload["rates"]
            if to_code not in rates:
                raise ValueError(f"Exchange rate for {to_code} was not returned.")

            rate = float(rates[to_code])
            converted = amount * rate
            updated_utc = payload.get("time_last_update_utc", "Latest available")

            self.root.after(
                0,
                self._on_conversion_success,
                amount,
                from_code,
                to_code,
                rate,
                converted,
                updated_utc,
            )
        except (URLError, HTTPError, TimeoutError, ValueError, KeyError) as exc:
            self.root.after(0, self._on_conversion_error, str(exc))

    def _on_conversion_success(
        self,
        amount: float,
        from_code: str,
        to_code: str,
        rate: float,
        converted: float,
        updated_utc: str,
    ) -> None:
        self.is_loading = False
        self.convert_button.configure(state="normal", text="Convert")

        target_name, target_symbol = CURRENCIES.get(to_code, (to_code, ""))
        decimals = 0 if to_code in ("JPY", "KRW") else 2
        formatted_output = f"{target_symbol}{converted:,.{decimals}f} {to_code}"

        self.result_var.set(formatted_output)
        self.meta_var.set(
            f"{amount:,.2f} {from_code} = {formatted_output} ({target_name})\n"
            f"1 {from_code} = {rate:.4f} {to_code}  ·  Updated: {updated_utc}"
        )

    def _on_conversion_error(self, message: str) -> None:
        self.is_loading = False
        self.convert_button.configure(state="normal", text="Convert")
        self.error_var.set(f"Could not fetch live exchange rate: {message}")


def main() -> None:
    root = tk.Tk()
    MoneyConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
