import tkinter as tk
from tkinter import messagebox

class RetroMPGCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("MPG Calculator v1.0")
        self.root.geometry("420x340")
        self.root.configure(bg="#c0c0c0")
        self.root.resizable(False, False)
        
        # Vintage Windows Navy Titlebar
        title = tk.Label(
            root, 
            text="Miles Per Gallon (MPG) Calculator", 
            font=("MS Sans Serif", 11, "bold"),
            bg="#000080",
            fg="white",
            pady=6
        )
        title.pack(fill="x", padx=8, pady=8)
        
        # Inner Frame with 3D Bevel Relief
        frame = tk.Frame(root, bg="#c0c0c0", bd=2, relief="groove")
        frame.pack(padx=12, pady=5, fill="both", expand=True)
        
        # Input Field 1: Miles Driven
        tk.Label(
            frame, 
            text="Miles Driven:", 
            bg="#c0c0c0", 
            font=("MS Sans Serif", 9, "bold")
        ).grid(row=0, column=0, padx=12, pady=12, sticky="w")
        
        self.miles_entry = tk.Entry(
            frame, 
            bd=2, 
            relief="sunken", 
            font=("MS Sans Serif", 9),
            width=22
        )
        self.miles_entry.grid(row=0, column=1, padx=12, pady=12)
        self.miles_entry.focus()
        
        # Input Field 2: Gallons of Gas Used
        tk.Label(
            frame, 
            text="Gallons Used:", 
            bg="#c0c0c0", 
            font=("MS Sans Serif", 9, "bold")
        ).grid(row=1, column=0, padx=12, pady=12, sticky="w")
        
        self.gallons_entry = tk.Entry(
            frame, 
            bd=2, 
            relief="sunken", 
            font=("MS Sans Serif", 9),
            width=22
        )
        self.gallons_entry.grid(row=1, column=1, padx=12, pady=12)
        
        # Tactile Raised Calculate Button
        calc_btn = tk.Button(
            frame, 
            text="Calculate MPG", 
            command=self.calculate_mpg,
            bg="#c0c0c0",
            bd=3,
            relief="raised",
            font=("MS Sans Serif", 9, "bold"),
            padx=14,
            pady=4,
            activebackground="#a0a0a0"
        )
        calc_btn.grid(row=2, column=0, columnspan=2, pady=14)
        
        # Result Display Box (Formatted to 1 decimal place .1f)
        self.result_var = tk.StringVar(value="Result: -- MPG")
        result_lbl = tk.Label(
            frame, 
            textvariable=self.result_var, 
            font=("MS Sans Serif", 12, "bold"),
            bg="#c0c0c0",
            fg="#000080"
        )
        result_lbl.grid(row=3, column=0, columnspan=2, pady=8)

    def calculate_mpg(self):
        try:
            miles_str = self.miles_entry.get().strip()
            gallons_str = self.gallons_entry.get().strip()
            
            if not miles_str or not gallons_str:
                messagebox.showwarning("Input Error", "Please enter both miles driven and gallons used.")
                self.result_var.set("Result: -- MPG")
                return
                
            miles = float(miles_str)
            gallons = float(gallons_str)
            
            if miles < 0:
                messagebox.showerror("Validation Error", "Miles driven cannot be negative.")
                self.result_var.set("Result: Error")
                return
                
            if gallons <= 0:
                messagebox.showerror("Validation Error", "Gallons of gas used must be greater than zero.")
                self.result_var.set("Result: Error")
                return
                
            # Calculate MPG
            mpg = miles / gallons
            
            # Format result to ONE decimal place (.1f)
            self.result_var.set(f"Result: {mpg:.1f} MPG")
            
        except ValueError:
            messagebox.showerror("Type Error", "Please enter valid numerical values.")
            self.result_var.set("Result: Error")

if __name__ == "__main__":
    root = tk.Tk()
    app = RetroMPGCalculator(root)
    root.mainloop()
