import tkinter as tk
from tkinter import messagebox
from datetime import datetime

def calculate_age():
    try:
        year = int(entry_year.get())
        month = int(entry_month.get())
        day = int(entry_day.get())
        birth_date = datetime(year, month, day)
        today = datetime.today()
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
        messagebox.showinfo("Age", f"Your age is: {age} years")
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter valid numbers for year, month, and day.")

root = tk.Tk()
root.title("Age Calculator")

tk.Label(root, text="Birth Year:").grid(row=0, column=0)
entry_year = tk.Entry(root)
entry_year.grid(row=0, column=1)

tk.Label(root, text="Birth Month:").grid(row=1, column=0)
entry_month = tk.Entry(root)
entry_month.grid(row=1, column=1)

tk.Label(root, text="Birth Day:").grid(row=2, column=0)
entry_day = tk.Entry(root)
entry_day.grid(row=2, column=1)

tk.Button(root, text="Calculate Age", command=calculate_age).grid(row=3, column=0, columnspan=2)

root.mainloop()

# age calculator