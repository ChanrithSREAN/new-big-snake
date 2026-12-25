import tkinter as tk


def calculate(first: float, operator: str, second: float) -> float:
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    if operator == "/":
        if second == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return first / second
    raise ValueError("Invalid operator. Choose +, -, *, or /.")


def main() -> None:
    root = tk.Tk()
    root.title("Calculator")
    root.geometry("320x420")
    root.minsize(280, 360)
    root.configure(bg="#202124")

    display_value = tk.StringVar(value="0")
    display = tk.Entry(
        root,
        textvariable=display_value,
        font=("Segoe UI", 28),
        justify="right",
        state="readonly",
        readonlybackground="#202124",
        foreground="white",
        borderwidth=0,
    )
    display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=16, pady=20)

    first_operand: float | None = None
    pending_operator: str | None = None
    replace_display = False

    def enter_digit(digit: str) -> None:
        nonlocal replace_display
        current = display_value.get()
        if replace_display or current == "Error":
            current = "0"
            replace_display = False

        if digit == ".":
            if "." not in current:
                display_value.set(current + ".")
        elif current == "0":
            display_value.set(digit)
        else:
            display_value.set(current + digit)

    def choose_operator(operator: str) -> None:
        nonlocal first_operand, pending_operator, replace_display
        if display_value.get() == "Error":
            return

        current = float(display_value.get())
        if pending_operator is not None and not replace_display:
            try:
                current = calculate(first_operand, pending_operator, current)
            except ZeroDivisionError:
                display_value.set("Error")
                pending_operator = None
                replace_display = True
                return
            display_value.set(f"{current:g}")

        first_operand = current
        pending_operator = operator
        replace_display = True

    def show_result() -> None:
        nonlocal first_operand, pending_operator, replace_display
        if pending_operator is None or first_operand is None:
            return

        second_operand = float(display_value.get())
        try:
            result = calculate(first_operand, pending_operator, second_operand)
        except ZeroDivisionError:
            display_value.set("Error")
        else:
            display_value.set(f"{result:g}")

        first_operand = None
        pending_operator = None
        replace_display = True

    def clear() -> None:
        nonlocal first_operand, pending_operator, replace_display
        display_value.set("0")
        first_operand = None
        pending_operator = None
        replace_display = False

    buttons = (
        ("7", "8", "9", "÷"),
        ("4", "5", "6", "×"),
        ("1", "2", "3", "-"),
        ("C", "0", ".", "+"),
    )

    for row_index, row in enumerate(buttons, start=1):
        for column_index, label in enumerate(row):
            if label.isdigit() or label == ".":
                command = lambda value=label: enter_digit(value)
            elif label == "C":
                command = clear
            else:
                operator = {"×": "*", "÷": "/"}.get(label, label)
                command = lambda value=operator: choose_operator(value)

            button = tk.Button(
                root,
                text=label,
                command=command,
                font=("Segoe UI", 18),
                bg="#3c4043" if label not in ("+", "-", "×", "÷") else "#8ab4f8",
                fg="white" if label not in ("+", "-", "×", "÷") else "#202124",
                activebackground="#5f6368",
                activeforeground="white",
                borderwidth=0,
            )
            button.grid(
                row=row_index,
                column=column_index,
                sticky="nsew",
                padx=4,
                pady=4,
            )

    equals_button = tk.Button(
        root,
        text="=",
        command=show_result,
        font=("Segoe UI", 18),
        bg="#8ab4f8",
        fg="#202124",
        activebackground="#aecbfa",
        borderwidth=0,
    )
    equals_button.grid(row=5, column=0, columnspan=4, sticky="nsew", padx=4, pady=4)

    for column in range(4):
        root.grid_columnconfigure(column, weight=1, uniform="buttons")
    for row in range(1, 6):
        root.grid_rowconfigure(row, weight=1, uniform="buttons")

    root.mainloop()


if __name__ == "__main__":
    main()