"""Stock Market Investment Tool GUI"""

import tkinter as tk
from app import percentage_to_cash, get_allocation


def calculate_allocation(age_entry, salary_entry, expense_entry, result_label):
    """Calculate and display investment allocation based on user input"""
    try:
        age = int(age_entry.get())
        salary = float(salary_entry.get())
        expense = float(expense_entry.get())
        investable_amount = salary - expense

        if investable_amount < 0:
            result_label.config(text="Error: Expense cannot exceed salary!")
            return

        equity, large_cap, mid_cap, small_cap, dept, gold = get_allocation(age)
        result = f'''investable amount is: {investable_amount}

investment breakdown is:
equity: {percentage_to_cash(investable_amount, equity)}
    large_cap: {percentage_to_cash(investable_amount, large_cap)}
    mid_cap: {percentage_to_cash(investable_amount, mid_cap)}
    small_cap: {percentage_to_cash(investable_amount, small_cap)}
dept: {percentage_to_cash(investable_amount, dept)}
gold/alternatives: {percentage_to_cash(investable_amount, gold)}'''
        result_label.config(text=result)
    except ValueError:
        result_label.config(text="Error: Please enter valid numbers for all fields")


def main():
    """Create and run the GUI application"""
    root = tk.Tk()
    root.title("Stock Market Investment Tool")
    root.geometry("500x450")

    label = tk.Label(root, text="Enter your details", font=("Arial", 16, "bold"))
    label.pack()

    frame = tk.Frame(root)
    frame.pack()

    # Fetch age from user
    age_label = tk.Label(frame, text="Age:")
    age_label.grid(row=0, column=0, padx=5, pady=5,sticky='w')
    age_entry = tk.Entry(frame)
    age_entry.grid(row=0, column=1, padx=5, pady=5)

    # Fetch salary from user
    salary_label = tk.Label(frame, text="Monthly Salary:")
    salary_label.grid(row=1, column=0, padx=5, pady=5,sticky='w')
    salary_entry = tk.Entry(frame)
    salary_entry.grid(row=1, column=1, padx=5, pady=5)

    # Fetch expense from user
    expense_label = tk.Label(frame, text="Monthly Expense:")
    expense_label.grid(row=2, column=0, padx=5, pady=5,sticky='w')
    expense_entry = tk.Entry(frame)
    expense_entry.grid(row=2, column=1, padx=5, pady=5)

    # Result label
    result_label = tk.Label(root, text="", justify=tk.LEFT, font=("Arial", 12,))
    result_label.pack(padx=10, pady=10)

    # Button to calculate investable amount
    button = tk.Button(
        root,
        text="Calculate Investable Amount",
        command=lambda: calculate_allocation(age_entry, salary_entry, expense_entry, result_label)
    )
    button.pack(padx=10, pady=10)

    root.mainloop()


if __name__ == "__main__":
    main()
