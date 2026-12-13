"""
CurrencyDesk — Python Tkinter Money Converter GUI
Uses live public exchange rates from https://open.er-api.com/v6/latest/{base}
Standard library only (tkinter, urllib.request, json, threading).
"""

import json
import threading
import tkinter as tk
from pathlib import Path
from tkinter import ttk
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = None
    ImageTk = None

API_BASE_URL = "https://open.er-api.com/v6/latest/{base}"
PROFILE_IMAGE_PATHS = [
    Path(__file__).resolve().parent.parent / "public" / "assets" / "aistudio" / "Rick_Bird_93fd75b9.jpg",
    Path(__file__).resolve().parent / "Rick_Bird_93fd75b9.jpg",
]
PROFILE_IMAGE_PNG_B64 = (
    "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"
    "AAAABJRU5ErkJggg=="
)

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
        self.root.geometry("560x530")
        self.root.minsize(500, 490)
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
            background="#DC2626",
            foreground="#FFFFFF",
            font=("TkDefaultFont", 11, "bold"),
            padding=(16, 10),
            borderwidth=0,
        )
        style.map(
            "Convert.TButton",
            background=[("active", "#B91C1C"), ("disabled", "#94A3B8")],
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

    def _load_profile_image(self):
        if Image is not None and ImageTk is not None:
            for candidate in PROFILE_IMAGE_PATHS:
                if candidate.exists():
                    try:
                        img = Image.open(candidate).convert("RGB")
                        resampling = getattr(Image, "Resampling", Image).LANCZOS
                        img = img.resize((56, 56), resampling)
                        return ImageTk.PhotoImage(img)
                    except OSError:
                        pass
        try:
            return tk.PhotoImage(data=PROFILE_IMAGE_PNG_B64)
        except tk.TclError:
            return None

    def _build_ui(self) -> None:
        outer = ttk.Frame(self.root, style="App.TFrame", padding=24)
        outer.pack(fill="both", expand=True)

        header_row = ttk.Frame(outer, style="App.TFrame")
        header_row.pack(fill="x", pady=(0, 16))

        self.profile_photo = self._load_profile_image()
        if self.profile_photo is not None:
            photo_frame = tk.Frame(
                header_row,
                bg="#FFFFFF",
                highlightbackground="#CBD5E1",
                highlightthickness=1,
                padx=2,
                pady=2,
            )
            photo_frame.pack(side="right", anchor="ne", padx=(12, 0))
            tk.Label(photo_frame, image=self.profile_photo, bg="#FFFFFF", bd=0).pack()

        title_col = ttk.Frame(header_row, style="App.TFrame")
        title_col.pack(side="left", fill="x", expand=True)

        ttk.Label(title_col, text="Money Converter", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            title_col,
            text="Convert amounts using live public exchange rates.",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(2, 0))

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
