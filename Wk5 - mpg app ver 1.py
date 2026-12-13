import tkinter as tk
from tkinter import ttk, messagebox

class MPGCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Miles Per Gallon (MPG) Calculator")
        self.root.geometry("420x340")
        self.root.resizable(False, False)
        
        # Apply standard padding
        pad_options = {'padx': 15, 'pady': 10}
        
        # App Header
        header = ttk.Label(
            root, 
            text="MPG Calculator", 
            font=("Segoe UI", 16, "bold")
        )
        header.grid(row=0, column=0, columnspan=2, pady=(20, 10))
        
        # Input Field 1: Miles Driven
        ttk.Label(
            root, 
            text="Miles Driven:", 
            font=("Segoe UI", 10)
        ).grid(row=1, column=0, sticky="w", **pad_options)
        
        self.miles_entry = ttk.Entry(root, width=22)
        self.miles_entry.grid(row=1, column=1, **pad_options)
        self.miles_entry.focus()
        
        # Input Field 2: Gallons of Gas Used
        ttk.Label(
            root, 
            text="Gallons of Gas Used:", 
            font=("Segoe UI", 10)
        ).grid(row=2, column=0, sticky="w", **pad_options)
        
        self.gallons_entry = ttk.Entry(root, width=22)
        self.gallons_entry.grid(row=2, column=1, **pad_options)
        
        # Calculate Button
        self.calc_btn = ttk.Button(
            root, 
            text="Calculate MPG", 
            command=self.calculate_mpg
        )
        self.calc_btn.grid(row=3, column=0, columnspan=2, pady=15)
        
        # Result Display (Formatted to 1 decimal place)
        self.result_var = tk.StringVar(value="MPG: --")
        self.result_label = ttk.Label(
            root, 
            textvariable=self.result_var, 
            font=("Segoe UI", 13, "bold"),
            foreground="#1e40af"
        )
        self.result_label.grid(row=4, column=0, columnspan=2, pady=10)

    def calculate_mpg(self):
        try:
            miles_raw = self.miles_entry.get().strip()
            gallons_raw = self.gallons_entry.get().strip()
            
            if not miles_raw or not gallons_raw:
                messagebox.showwarning(
                    "Input Error", 
                    "Please fill in both Miles Driven and Gallons Used fields."
                )
                return
                
            miles = float(miles_raw)
            gallons = float(gallons_raw)
            
            if miles < 0:
                messagebox.showerror(
                    "Validation Error", 
                    "Miles driven cannot be negative."
                )
                return
                
            if gallons <= 0:
                messagebox.showerror(
                    "Validation Error", 
                    "Gallons of gas used must be greater than zero."
                )
                return
                
            # Calculate Miles Per Gallon
            mpg = miles / gallons
            
            # Display result with ONE decimal place (.1f)
            self.result_var.set(f"MPG: {mpg:.1f}")
            
        except ValueError:
            messagebox.showerror(
                "Input Error", 
                "Please enter valid numerical values for miles and gallons."
            )

if __name__ == "__main__":
    root = tk.Tk()
    app = MPGCalculatorApp(root)
    root.mainloop()