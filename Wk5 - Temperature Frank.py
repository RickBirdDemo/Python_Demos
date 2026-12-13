import tkinter as tk
from tkinter import ttk

class TemperatureConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Temperature Converter")
        self.root.geometry("400x360")
        self.root.resizable(False, False)
        self.root.configure(bg="#F9FAFB")

        # Configure styles
        style = ttk.Style()
        style.theme_use('clam')
        
        # Main Title
        title_label = tk.Label(
            root, 
            text="Temperature Converter", 
            font=("Helvetica", 18, "bold"),
            bg="#F9FAFB",
            fg="#111827"
        )
        title_label.pack(pady=(20, 10))

        # Mode Selection (Celsius to Fahrenheit / Fahrenheit to Celsius)
        self.mode_var = tk.StringVar(value="C_to_F")
        
        mode_frame = tk.Frame(root, bg="#F9FAFB")
        mode_frame.pack(pady=5)

        r1 = tk.Radiobutton(
            mode_frame, 
            text="Celsius ➔ Fahrenheit", 
            variable=self.mode_var, 
            value="C_to_F",
            command=self.on_mode_change,
            bg="#F9FAFB",
            font=("Helvetica", 10, "bold"),
            activebackground="#F9FAFB"
        )
        r1.pack(side="left", padx=10)

        r2 = tk.Radiobutton(
            mode_frame, 
            text="Fahrenheit ➔ Celsius", 
            variable=self.mode_var, 
            value="F_to_C",
            command=self.on_mode_change,
            bg="#F9FAFB",
            font=("Helvetica", 10, "bold"),
            activebackground="#F9FAFB"
        )
        r2.pack(side="left", padx=10)

        # Input Frame
        input_frame = tk.Frame(root, bg="#FFFFFF", highlightbackground="#E5E7EB", highlightthickness=1, padx=15, pady=15)
        input_frame.pack(pady=15, padx=25, fill="x")

        self.input_label = tk.Label(
            input_frame, 
            text="Enter Celsius (°C):", 
            font=("Helvetica", 11),
            bg="#FFFFFF",
            fg="#374151"
        )
        self.input_label.pack(anchor="w", pady=(0, 5))

        # Entry string variable with write trace for instant live updates
        self.entry_var = tk.StringVar()
        self.entry_var.trace_add("write", self.calculate)

        self.entry = tk.Entry(
            input_frame, 
            textvariable=self.entry_var, 
            font=("Helvetica", 14),
            bd=1,
            relief="solid"
        )
        self.entry.pack(fill="x", ipady=4)

        # Output Card
        output_frame = tk.Frame(root, bg="#EFF6FF", highlightbackground="#BFDBFE", highlightthickness=1, padx=15, pady=12)
        output_frame.pack(pady=5, padx=25, fill="x")

        output_title = tk.Label(
            output_frame, 
            text="CONVERTED OUTPUT", 
            font=("Helvetica", 9, "bold"),
            bg="#EFF6FF",
            fg="#1E40AF"
        )
        output_title.pack()

        self.output_label = tk.Label(
            output_frame, 
            text="77.00 °F", 
            font=("Helvetica", 24, "bold"),
            bg="#EFF6FF",
            fg="#2563EB"
        )
        self.output_label.pack(pady=(4, 0))

        # Initial calculation default
        self.entry_var.set("25")

    def on_mode_change(self):
        if self.mode_var.get() == "C_to_F":
            self.input_label.config(text="Enter Celsius (°C):")
        else:
            self.input_label.config(text="Enter Fahrenheit (°F):")
        self.calculate()

    def calculate(self, *args):
        val_str = self.entry_var.get().strip()
        if not val_str:
            unit = "°F" if self.mode_var.get() == "C_to_F" else "°C"
            self.output_label.config(text=f"-- {unit}")
            return

        try:
            val = float(val_str)
            if self.mode_var.get() == "C_to_F":
                converted = (val * 9/5) + 32
                self.output_label.config(text=f"{converted:.2f} °F")
            else:
                converted = (val - 32) * 5/9
                self.output_label.config(text=f"{converted:.2f} °C")
        except ValueError:
            self.output_label.config(text="Invalid Input")

if __name__ == "__main__":
    root = tk.Tk()
    app = TemperatureConverterApp(root)
    root.mainloop()
