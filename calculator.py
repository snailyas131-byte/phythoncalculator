import ast
import math
import tkinter as tk
from tkinter import messagebox


class SafeEvaluator(ast.NodeVisitor):
    def __init__(self):
        self.allowed_names = {"pi": math.pi, "e": math.e, "tau": math.tau}
        self.allowed_funcs = {
            "abs": abs,
            "round": round,
            "sqrt": math.sqrt,
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "log": math.log,
            "log10": math.log10,
            "factorial": math.factorial,
        }

    def evaluate(self, expression: str):
        expression = expression.strip()
        if not expression:
            raise ValueError("Empty expression")
        expression = expression.replace("^", "**")
        node = ast.parse(expression, mode="eval")
        return self.visit(node.body)

    def visit_Expression(self, node):
        return self.visit(node.body)

    def visit_BinOp(self, node):
        left = self.visit(node.left)
        right = self.visit(node.right)
        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return left - right
        if isinstance(node.op, ast.Mult):
            return left * right
        if isinstance(node.op, ast.Div):
            if right == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            return left / right
        if isinstance(node.op, ast.FloorDiv):
            if right == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            return left // right
        if isinstance(node.op, ast.Mod):
            if right == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            return left % right
        if isinstance(node.op, ast.Pow):
            return left ** right
        raise ValueError("Unsupported operator")

    def visit_UnaryOp(self, node):
        operand = self.visit(node.operand)
        if isinstance(node.op, ast.UAdd):
            return +operand
        if isinstance(node.op, ast.USub):
            return -operand
        raise ValueError("Unsupported unary operator")

    def visit_Constant(self, node):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Only numbers are supported")

    def visit_Name(self, node):
        if node.id in self.allowed_names:
            return self.allowed_names[node.id]
        raise ValueError(f"Unsupported name: {node.id}")

    def visit_Call(self, node):
        if not isinstance(node.func, ast.Name):
            raise ValueError("Only simple function calls are supported")
        func_name = node.func.id
        if func_name not in self.allowed_funcs:
            raise ValueError(f"Unsupported function: {func_name}")
        if node.keywords:
            raise ValueError("Keyword arguments are not supported")
        args = [self.visit(arg) for arg in node.args]
        return self.allowed_funcs[func_name](*args)

    def generic_visit(self, node):
        raise ValueError(f"Unsupported syntax: {type(node).__name__}")


def evaluate_expression(expression: str):
    return SafeEvaluator().evaluate(expression)


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.resizable(False, False)
        self.root.configure(bg="#f3f6fb")
        self.root.geometry("360x520")

        self.display_var = tk.StringVar(value="")
        display = tk.Entry(
            root,
            textvariable=self.display_var,
            justify="right",
            font=("Segoe UI", 20),
            bd=8,
            relief="flat",
            bg="#ffffff",
            fg="#0f172a",
        )
        display.grid(row=0, column=0, columnspan=5, sticky="nsew", padx=10, pady=10)
        display.focus_set()

        buttons = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3), ("C", 1, 4),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3), ("(", 2, 4),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3), (")", 3, 4),
            ("0", 4, 0), (".", 4, 1), ("^", 4, 2), ("%", 4, 3), ("+", 4, 4),
        ]

        for label, row, col in buttons:
            button = tk.Button(
                root,
                text=label,
                width=6,
                height=2,
                font=("Segoe UI", 13, "bold"),
                bg="#ffffff",
                fg="#0f172a",
                relief="flat",
                command=lambda value=label: self.handle_button(value),
            )
            button.grid(row=row, column=col, padx=4, pady=4)

        equals_btn = tk.Button(
            root,
            text="=",
            width=14,
            height=2,
            font=("Segoe UI", 13, "bold"),
            bg="#2563eb",
            fg="#ffffff",
            relief="flat",
            command=self.calculate,
        )
        equals_btn.grid(row=5, column=0, columnspan=3, padx=4, pady=4)

        back_btn = tk.Button(
            root,
            text="⌫",
            width=14,
            height=2,
            font=("Segoe UI", 13, "bold"),
            bg="#f59e0b",
            fg="#ffffff",
            relief="flat",
            command=self.backspace,
        )
        back_btn.grid(row=5, column=3, columnspan=2, padx=4, pady=4)

        root.bind("<Return>", lambda event: self.calculate())
        root.bind("<Escape>", lambda event: self.clear())
        root.bind("<BackSpace>", lambda event: self.backspace())

    def handle_button(self, value):
        if value == "C":
            self.clear()
            return
        current = self.display_var.get()
        self.display_var.set(current + value)

    def clear(self):
        self.display_var.set("")

    def backspace(self):
        current = self.display_var.get()
        self.display_var.set(current[:-1])

    def calculate(self):
        expression = self.display_var.get()
        if not expression:
            return
        try:
            result = evaluate_expression(expression)
            self.display_var.set(str(result))
        except Exception as exc:
            messagebox.showerror("Invalid expression", str(exc))


if __name__ == "__main__":
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()
