import math
import re
import tkinter as tk

# ---------- Angle mode ----------
angle_mode = "DEG"

def to_rad(x):
    return math.radians(x) if angle_mode == "DEG" else x

def sin(x):
    return math.sin(to_rad(x))

def cos(x):
    return math.cos(to_rad(x))

def tan(x):
    return math.tan(to_rad(x))

def log10(x):
    return math.log10(x)

def ln(x):
    return math.log(x)

def sqrt(x):
    if x < 0:
        raise ValueError("Square root of a negative number")
    return math.sqrt(x)

def factorial(n):
    if n < 0 or int(n) != n:
        raise ValueError("Factorial needs a non-negative integer")
    return math.factorial(int(n))

# ---------- Calculator ----------
class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.expr = ""
        self.display = tk.StringVar()

        root.title("Scientific Calculator")
        root.geometry("440x520")
        root.configure(bg="#1e1e2e")
        root.resizable(False, False)

        self.mode_btn = tk.Button(
            root, text="DEG", command=self.toggle_mode,
            font=("Arial", 11, "bold"), bg="#89b4fa", fg="#11111b",
            activebackground="#74c7ec", relief="flat", width=6
        )
        self.mode_btn.grid(row=0, column=0, sticky="w", padx=10, pady=(10, 0))

        entry = tk.Entry(
            root, textvariable=self.display, font=("Consolas", 24),
            justify="right", bd=8, insertwidth=2, bg="#f5f5f5",
            fg="#11111b"
        )
        entry.grid(row=1, column=0, columnspan=5, sticky="nsew",
                   padx=10, pady=10, ipady=10)

        buttons = [
            ("AC", 2, 0), ("⌫", 2, 1), ("(", 2, 2), (")", 2, 3), ("÷", 2, 4),
            ("sin", 3, 0), ("cos", 3, 1), ("tan", 3, 2), ("log", 3, 3), ("×", 3, 4),
            ("ln", 4, 0), ("√", 4, 1), ("!", 4, 2), ("^", 4, 3), ("−", 4, 4),
            ("7", 5, 0), ("8", 5, 1), ("9", 5, 2), ("π", 5, 3), ("+", 5, 4),
            ("4", 6, 0), ("5", 6, 1), ("6", 6, 2), ("e", 6, 3), ("=", 6, 4),
            ("1", 7, 0), ("2", 7, 1), ("3", 7, 2), ("0", 7, 3), (".", 7, 4),
        ]

        for text, row, col in buttons:
            self.make_button(text, row, col)

    def make_button(self, text, row, col):
        if text == "AC":
            cmd, bg = self.clear, "#f9e2af"
        elif text == "⌫":
            cmd, bg = self.backspace, "#f9e2af"
        elif text == "=":
            cmd, bg = self.calculate, "#f38ba8"
        elif text in ("÷", "×", "−", "+", "^"):
            cmd, bg = lambda t=text: self.press(t), "#89b4fa"
        elif text in ("sin", "cos", "tan", "log", "ln", "√", "!"):
            cmd, bg = lambda t=text: self.press_function(t), "#a6e3a1"
        else:
            cmd, bg = lambda t=text: self.press(t), "#cdd6f4"

        btn = tk.Button(
            self.root, text=text, command=cmd,
            font=("Arial", 14, "bold"), bg=bg, fg="#11111b",
            activebackground="#bac2de", relief="flat",
            width=5, height=2
        )
        btn.grid(row=row, column=col, padx=3, pady=3, sticky="nsew")

    def press(self, key):
        self.expr += str(key)
        self.display.set(self.expr)

    def press_function(self, key):
        mapping = {
            "sin": "sin(",
            "cos": "cos(",
            "tan": "tan(",
            "log": "log10(",
            "ln": "ln(",
            "√": "sqrt(",
            "!": "!",
        }
        self.expr += mapping[key]
        self.display.set(self.expr)

    def clear(self):
        self.expr = ""
        self.display.set("")

    def backspace(self):
        self.expr = self.expr[:-1]
        self.display.set(self.expr)

    def toggle_mode(self):
        global angle_mode
        angle_mode = "RAD" if angle_mode == "DEG" else "DEG"
        self.mode_btn.config(text=angle_mode)

    def calculate(self):
        if not self.expr.strip():
            return

        expression = self.expr
        expression = expression.replace("×", "*").replace("÷", "/")
        expression = expression.replace("−", "-").replace("^", "**")
        expression = expression.replace("π", "pi").replace("√", "sqrt")
        expression = re.sub(r"(\d+(?:\.\d+)?)!", r"factorial(\1)", expression)

        namespace = {
            "sin": sin, "cos": cos, "tan": tan,
            "log10": log10, "ln": ln, "sqrt": sqrt,
            "factorial": factorial,
            "pi": math.pi, "e": math.e,
        }

        try:
            result = eval(expression, {"__builtins__": None}, namespace)
            if isinstance(result, complex):
                raise ValueError("Complex result")
            if abs(result) < 1e-12:
                result = 0
            result = round(result, 12)
            if float(result).is_integer():
                result = int(result)
            self.expr = str(result)
            self.display.set(self.expr)
        except Exception:
            self.display.set("Error")
            self.expr = ""


if __name__ == "__main__":
    root = tk.Tk()
    app = ScientificCalculator(root)
    root.bind("<Return>", lambda event: app.calculate())
    root.bind("<Escape>", lambda event: app.clear())
    root.mainloop()