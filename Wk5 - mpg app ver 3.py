import tkinter as tk
from tkinter import messagebox, ttk

class MPGCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MPG Calculator")
        self.root.geometry("440x560")
        self.root.resizable(False, False)
        self.root.configure(bg="#f8fafc")

        # Title Section Banner
        header_frame = tk.Frame(root, bg="#dc2626")
        header_frame.pack(fill="x", pady=(0, 10))
        
        title_label = tk.Label(
            header_frame, 
            text="🚗 MPG Calculator", 
            font=("Segoe UI", 16, "bold"), 
            bg="#dc2626", 
            fg="#ffffff"
        )
        title_label.pack(pady=(14, 2))
        
        subtitle = tk.Label(
            header_frame, 
            text="Calculate your vehicle's fuel efficiency", 
            font=("Segoe UI", 9), 
            bg="#dc2626", 
            fg="#fee2e2"
        )
        subtitle.pack(pady=(0, 14))

        # Input Form Frame
        form_frame = tk.Frame(root, bg="#f8fafc")
        form_frame.pack(fill="both", expand=True, padx=30, pady=10)

        # Miles Driven Input
        tk.Label(form_frame, text="Miles Driven:", bg="#f8fafc", font=("Segoe UI", 10, "bold"), anchor="w").pack(fill="x", pady=(5, 2))
        self.miles_entry = ttk.Entry(form_frame, font=("Segoe UI", 11))
        self.miles_entry.pack(fill="x", ipady=5)
        self.miles_entry.focus()

        # Gallons Used Input
        tk.Label(form_frame, text="Gallons of Gas Used:", bg="#f8fafc", font=("Segoe UI", 10, "bold"), anchor="w").pack(fill="x", pady=(10, 2))
        self.gallons_entry = ttk.Entry(form_frame, font=("Segoe UI", 11))
        self.gallons_entry.pack(fill="x", ipady=5)

        # Gas Price Optional Input
        tk.Label(form_frame, text="Gas Price per Gallon ($ - optional):", bg="#f8fafc", font=("Segoe UI", 10), anchor="w").pack(fill="x", pady=(10, 2))
        self.price_entry = ttk.Entry(form_frame, font=("Segoe UI", 11))
        self.price_entry.insert(0, "3.50")
        self.price_entry.pack(fill="x", ipady=5)

        # Action Buttons
        btn_frame = tk.Frame(form_frame, bg="#f8fafc")
        btn_frame.pack(fill="x", pady=15)

        calc_btn = tk.Button(
            btn_frame, 
            text="Calculate MPG", 
            command=self.calculate_mpg, 
            bg="#dc2626", 
            fg="#ffffff", 
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            activebackground="#b91c1c",
            activeforeground="#ffffff",
            cursor="hand2"
        )
        calc_btn.pack(side="left", fill="x", expand=True, padx=(0, 5), ipady=6)

        clear_btn = tk.Button(
            btn_frame, 
            text="Reset", 
            command=self.clear_fields, 
            bg="#e2e8f0", 
            fg="#475569", 
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            activebackground="#cbd5e1",
            cursor="hand2"
        )
        clear_btn.pack(side="right", ipady=6, padx=(5, 0))

        # Output Card - Ample height for results display
        self.result_card = tk.Frame(form_frame, bg="#ffffff", highlightbackground="#e2e8f0", highlightthickness=1, bd=0)
        self.result_card.pack(fill="x", pady=10, ipady=16, padx=5)

        self.mpg_result_label = tk.Label(
            self.result_card, 
            text="--.-- MPG", 
            font=("Segoe UI", 22, "bold"), 
            bg="#ffffff", 
            fg="#dc2626"
        )
        self.mpg_result_label.pack(pady=(6, 2))

        self.details_label = tk.Label(
            self.result_card, 
            text="Enter miles driven and gallons used to compute efficiency.", 
            font=("Segoe UI", 9), 
            bg="#ffffff", 
            fg="#64748b",
            wraplength=340
        )
        self.details_label.pack(pady=(2, 6))

        # Enter key shortcut
        self.root.bind('<Return>', lambda event: self.calculate_mpg())

    def calculate_mpg(self):
        try:
            miles_str = self.miles_entry.get().strip()
            gallons_str = self.gallons_entry.get().strip()
            price_str = self.price_entry.get().strip()

            if not miles_str or not gallons_str:
                messagebox.showwarning("Input Error", "Please enter both miles driven and gallons used.")
                return

            miles = float(miles_str)
            gallons = float(gallons_str)

            if miles <= 0:
                messagebox.showerror("Invalid Input", "Miles driven must be greater than zero.")
                return

            if gallons <= 0:
                messagebox.showerror("Invalid Input", "Gallons used must be greater than zero.")
                return

            # Main MPG Calculation
            mpg = miles / gallons
            
            price = float(price_str) if price_str else 0.0
            total_cost = gallons * price
            cost_per_mile = total_cost / miles if miles > 0 else 0

            # Update Labels
            self.mpg_result_label.config(text=f"{mpg:.2f} MPG")

            # Determine Rating Category
            if mpg < 20:
                rating = "Low Efficiency"
            elif mpg < 30:
                rating = "Average Efficiency"
            elif mpg < 40:
                rating = "Good Efficiency"
            else:
                rating = "Excellent Efficiency"

            details = f"Rating: {rating} | Cost/Mile: ${cost_per_mile:.3f}" if price > 0 else f"Rating: {rating}"
            self.details_label.config(text=details)

        except ValueError:
            messagebox.showerror("Format Error", "Please enter valid numeric values for miles, gallons, and price.")

    def clear_fields(self):
        self.miles_entry.delete(0, tk.END)
        self.gallons_entry.delete(0, tk.END)
        self.price_entry.delete(0, tk.END)
        self.price_entry.insert(0, "3.50")
        self.mpg_result_label.config(text="--.-- MPG")
        self.details_label.config(text="Enter miles driven and gallons used to compute efficiency.")
        self.miles_entry.focus()

if __name__ == "__main__":
    root = tk.Tk()
    app = MPGCalculatorApp(root)
    root.mainloop()