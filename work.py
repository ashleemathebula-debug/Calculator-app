import tkinter as tk


class CalculatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.resizable(False, False)
        self.memory_value = 0.0
        self._build_ui()
        self._bind_keys()

    def _build_ui(self):
        self.display_var = tk.StringVar(value="0")

        display = tk.Entry(
            self,
            textvariable=self.display_var,
            font=("Segoe UI", 24),
            bd=0,
            bg="#f0f0f0",
            justify="right",
            state="readonly",
            readonlybackground="#f0f0f0",
        )
        display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10, pady=(10, 0))

        buttons = [
            ("MC", self._memory_clear),
            ("MR", self._memory_recall),
            ("M+", self._memory_add),
            ("M-", self._memory_subtract),
            ("C", self._clear),
            ("±", self._toggle_sign),
            ("%", self._percent),
            ("÷", lambda: self._append_operator("/")),
            ("7", lambda: self._append_digit("7")),
            ("8", lambda: self._append_digit("8")),
            ("9", lambda: self._append_digit("9")),
            ("×", lambda: self._append_operator("*")),
            ("4", lambda: self._append_digit("4")),
            ("5", lambda: self._append_digit("5")),
            ("6", lambda: self._append_digit("6")),
            ("-", lambda: self._append_operator("-")),
            ("1", lambda: self._append_digit("1")),
            ("2", lambda: self._append_digit("2")),
            ("3", lambda: self._append_digit("3")),
            ("+", lambda: self._append_operator("+")),
            ("0", lambda: self._append_digit("0")),
            (".", self._append_decimal),
            ("^", lambda: self._append_operator("**")),
            ("=", self._calculate),
        ]

        row = 1
        col = 0
        for text, command in buttons:
            button = tk.Button(
                self,
                text=text,
                command=command,
                font=("Segoe UI", 18),
                bd=0,
                fg="#333",
                bg="#ffffff" if text not in {"=", "÷", "×", "-", "+", "^"} else "#f2a33c",
                activebackground="#e5e5e5",
                padx=20,
                pady=20,
            )
            if text == "0":
                button.grid(row=row, column=col, columnspan=2, sticky="nsew")
                col += 2
            else:
                button.grid(row=row, column=col, sticky="nsew")
                col += 1

            if col > 3:
                col = 0
                row += 1

        for i in range(4):
            self.grid_columnconfigure(i, weight=1)
        for i in range(7):
            self.grid_rowconfigure(i, weight=1)

    def _bind_keys(self):
        for digit in "0123456789":
            self.bind(digit, lambda event, digit=digit: self._append_digit(digit))
        for key, operator in {
            "+": "+",
            "-": "-",
            "*": "*",
            "/": "/",
            "^": "**",
        }.items():
            self.bind(key, lambda event, operator=operator: self._append_operator(operator))
        self.bind(".", lambda event: self._append_decimal())
        self.bind("%", lambda event: self._percent())
        self.bind("<Return>", lambda event: self._calculate())
        self.bind("<KP_Enter>", lambda event: self._calculate())
        self.bind("<BackSpace>", lambda event: self._backspace())
        self.bind("<Delete>", lambda event: self._clear())
        self.bind("<Escape>", lambda event: self._clear())

    def _get_display(self):
        return self.display_var.get()

    def _set_display(self, value):
        self.display_var.set(value)

    def _append_digit(self, digit):
        current = self._get_display()
        if current in {"0", "Error"}:
            self._set_display(digit)
        else:
            self._set_display(current + digit)

    def _append_operator(self, operator):
        current = self._get_display()
        if current == "Error":
            return
        if current == "0" and operator == "-":
            self._set_display("-")
            return
        if current[-1] in "+-*/":
            self._set_display(current[:-1] + operator)
        else:
            self._set_display(current + operator)

    def _append_decimal(self):
        current = self._get_display()
        if current == "Error":
            self._set_display("0.")
            return
        last_token = current.split("+")[-1].split("-")[-1].split("*")[-1].split("/")[-1]
        if "." not in last_token:
            self._set_display(current + ".")

    def _toggle_sign(self):
        current = self._get_display()
        if current == "Error":
            return
        if current.startswith("-"):
            self._set_display(current[1:])
        elif current != "0":
            self._set_display("-" + current)

    def _percent(self):
        try:
            value = float(self._get_display())
            self._set_display(str(value / 100))
        except ValueError:
            self._set_display("Error")

    def _clear(self):
        self._set_display("0")

    def _backspace(self):
        current = self._get_display()
        if current in {"0", "Error"}:
            self._set_display("0")
            return
        if len(current) <= 1:
            self._set_display("0")
        else:
            self._set_display(current[:-1])

    def _memory_clear(self):
        self.memory_value = 0.0

    def _memory_recall(self):
        self._set_display(str(self.memory_value))

    def _memory_add(self):
        try:
            self.memory_value += float(self._get_display())
        except ValueError:
            self._set_display("Error")

    def _memory_subtract(self):
        try:
            self.memory_value -= float(self._get_display())
        except ValueError:
            self._set_display("Error")

    def _calculate(self):
        try:
            expression = self._get_display().replace("×", "*").replace("÷", "/")
            result = eval(expression, {"__builtins__": None}, {})
            self._set_display(str(result))
        except Exception:
            self._set_display("Error")


if __name__ == "__main__":
    app = CalculatorApp()
    app.mainloop()
