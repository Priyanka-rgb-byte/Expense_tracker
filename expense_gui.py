import matplotlib.pyplot as plt
from collections import defaultdict
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

FILE = "expenses.json"
expenses = []

# Load saved expenses
def load_expenses():
    global expenses
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                expenses = json.load(f)
        except (json.JSONDecodeError, OSError):
            expenses = []

# Save expenses
def save_expenses():
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=4)

# Add expense
def add_expense():
    name = name_entry.get().strip()
    category = category_box.get().strip()
    amount = amount_entry.get().strip()

    if not name or not category or not amount:
        messagebox.showwarning("Warning", "Fill all fields!")
        return

    try:
        amount = float(amount)
        if amount <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Enter a valid positive amount!")
        return

    expenses.append({
        "name": name,
        "category": category,
        "amount": amount
    })

    save_expenses()
    refresh_table()

    name_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    messagebox.showinfo("Success", "Expense added!")

# Refresh expense table
def refresh_table():
    for row in table.get_children():
        table.delete(row)

    for e in expenses:
        table.insert("", tk.END, values=(
            e["name"], e["category"], e["amount"]
        ))

    total_label.config(
        text=f"Total Spending: Rs. {sum(e['amount'] for e in expenses):.2f}"
    )

# Show highest expense
def highest_expense():
    if not expenses:
        messagebox.showinfo("Highest Expense", "No expenses recorded!")
        return

    high = max(expenses, key=lambda e: e["amount"])
    messagebox.showinfo(
        "Highest Expense",
        f"{high['name']} - Rs. {high['amount']:.2f}"
    )

# Show category summary
def category_summary():
    if not expenses:
        messagebox.showinfo("Category Summary", "No expenses recorded!")
        return

    summary = {}
    for e in expenses:
        cat = e["category"]
        summary[cat] = summary.get(cat, 0) + e["amount"]

    result = "\n".join(
        f"{cat}: Rs. {amount:.2f}"
        for cat, amount in summary.items()
    )

    messagebox.showinfo("Category Summary", result)

def show_chart():
    if not expenses:
        messagebox.showinfo("Chart", "No expenses recorded!")
        return

    summary = defaultdict(float)

    for e in expenses:
        summary[e["category"]] += e["amount"]

    categories = list(summary.keys())
    amounts = list(summary.values())

    plt.figure(figsize=(6, 6))
    plt.pie(amounts, labels=categories, autopct="%1.1f%%")
    plt.title("Expense Distribution")
    plt.show()

# Main window
root = tk.Tk()
root.title("Smart Expense Tracker")
root.geometry("750x600")
root.configure(bg="#eef2f7")

title = tk.Label(
    root, text="SMART EXPENSE TRACKER",
    font=("Arial", 22, "bold"),
    bg="#eef2f7", fg="#243b64"
)
title.pack(pady=20)

# Input frame
frame = tk.Frame(root, bg="white", padx=15, pady=15)
frame.pack(padx=20, fill="x")

tk.Label(frame, text="Expense Name", bg="white").grid(
    row=0, column=0, padx=10, pady=8
)
name_entry = tk.Entry(frame, width=20)
name_entry.grid(row=0, column=1)

tk.Label(frame, text="Category", bg="white").grid(
    row=0, column=2, padx=10
)
category_box = ttk.Combobox(
    frame, values=["Food", "Travel", "Shopping", "Bills", "Other"],
    width=17
)
category_box.grid(row=0, column=3)
category_box.set("Food")

tk.Label(frame, text="Amount (Rs.)", bg="white").grid(
    row=1, column=0, padx=10, pady=8
)
amount_entry = tk.Entry(frame, width=20)
amount_entry.grid(row=1, column=1)

tk.Button(
    frame, text="Add Expense",
    command=add_expense,
    bg="#243b64", fg="white",
    width=18
).grid(row=1, column=2, columnspan=2, pady=10)

# Expense table
tk.Label(
    root, text="Expense Records",
    font=("Arial", 15, "bold"),
    bg="#eef2f7"
).pack(pady=12)

table = ttk.Treeview(
    root, columns=("Name", "Category", "Amount"),
    show="headings", height=10
)

table.heading("Name", text="Expense Name")
table.heading("Category", text="Category")
table.heading("Amount", text="Amount (Rs.)")

table.pack(padx=20, fill="x")

# Total spending
total_label = tk.Label(
    root, text="Total Spending: Rs. 0.00",
    font=("Arial", 16, "bold"),
    bg="#eef2f7", fg="#16834a"
)
total_label.pack(pady=15)

# Buttons
buttons = tk.Frame(root, bg="#eef2f7")
buttons.pack(pady=10)

tk.Button(
    buttons, text="Highest Expense",
    command=highest_expense,
    width=18
).grid(row=0, column=0, padx=8)

tk.Button(
    buttons, text="Category Summary",
    command=category_summary,
    width=18
).grid(row=0, column=1, padx=8)

tk.Button(
    buttons, text="Exit",
    command=root.destroy,
    width=12, bg="#d9534f", fg="white"
).grid(row=0, column=2, padx=8)
tk.Button(
    buttons,
    text="Show Expense Chart",
    command=show_chart,
    width=18
).grid(row=1, column=0, columnspan=3, pady=10)


# Start application
load_expenses()
refresh_table()

root.mainloop()
