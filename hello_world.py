print("Hello, World!")

# explain above code
# The above code is a simple Python program that prints the text "Hello, World!" to the console.
# It uses the built-in print() function to output the specified string. This is often used as a first program when learning a new programming language.
# When you run this code, you will see the message "Hello, World!" displayed on the screen.
# To run this code, you can save it in a file named hello_world.py and execute it using a Python interpreter by running the command: python hello_world.py
# This program demonstrates the basic syntax of Python and how to output text.


#variables and data types
name = "Alice"  # string variable
age = 30        # integer variable
height = 5.5    # float variable
is_student = False  # boolean variable
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is Student:", is_student)
# The above code defines four variables of different data types: a string, an integer, a float, and a boolean.
# It then prints the values of these variables to the console using the print() function.
# When you run this code, it will display the values of the variables along with their labels.
# You can modify the values of the variables to see how the output changes.
# To run this code, you can add it to the same hello_world.py file and execute it using a Python interpreter by running the command: python hello_world.py
# This program demonstrates how to create and use variables in Python, as well as how to work with different data types.


#create a list of 10 numbers and print the sum
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  # list of numbers
total = sum(numbers)  # calculate the sum of the numbers in the list
print("Sum of numbers:", total)
# The above code creates a list of 10 numbers from 1 to 10 and calculates
# the sum of those numbers using the built-in sum() function.
# It then prints the total sum to the console using the print() function.
# When you run this code, it will display the message "Sum of numbers: 55" on the screen,
# since the sum of the numbers from 1 to 10 is 55.

#provide some prcatice questions on list

# Here are some practice questions on lists in Python:
# 1. Create a list of your favorite fruits and print each fruit on a new line
# 2. Write a program to find the largest number in a list of integers
# 3. Create a list of numbers and calculate the average of those numbers
# 4. Write a program to remove duplicates from a list
# 5. Create a list of strings and sort them in alphabetical order
# 6. Write a program to count the occurrences of a specific element in a list
# 7. Create a list of numbers and create a new list that contains only the even
#    numbers from the original list
# 8. Write a program to reverse a list without using the built-in reverse() method
# 9. Create a list of tuples, where each tuple contains a name and an age.
# 10. Write a program to merge two lists into a single list and remove any duplicates
# Try to solve these questions on your own to practice working with lists in Python!

#solve above list practice questions with code
# 1. Create a list of your favorite fruits and print each fruit on a new line
fruits = ["Apple", "Banana", "Cherry", "Date"]
for fruit in fruits:
    print(fruit)
# 2. Write a program to find the largest number in a list of integers
numbers = [3, 5, 2, 8, 1]
largest = max(numbers)
print("Largest number:", largest)
# 3. Create a list of numbers and calculate the average of those numbers
numbers = [10, 20, 30, 40, 50]
average = sum(numbers) / len(numbers)
print("Average:", average)
# 4. Write a program to remove duplicates from a list
numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = list(set(numbers))
print("Unique numbers:", unique_numbers)
# 5. Create a list of strings and sort them in alphabetical order
strings = ["banana", "apple", "cherry", "date"]
strings.sort()
print("Sorted strings:", strings)
# 6. Write a program to count the occurrences of a specific element in a list
numbers = [1, 2, 3, 2, 4, 2, 5]
count = numbers.count(2)
print("Occurrences of 2:", count)


def get_even_numbers(original_list):
    even_numbers = [num for num in original_list if num % 2 == 0]
    return even_numbers

even_numbers = get_even_numbers([1, 2, 3, 4, 5, 6])
print("Even numbers:", even_numbers)

odd_numbers = [1, 3, 5, 7, 9]
odd_numbers.reverse()

# create an employee management system using class that can add, remove, and display employees
class Employee:
    def __init__(self, name, position):
        self.name = name
        self.position = position

    def __str__(self):
        return f"{self.name} - {self.position}"

class EmployeeManagementSystem:
    def __init__(self):
        self.employees = []

    def add_employee(self, name, position):
        new_employee = Employee(name, position)
        self.employees.append(new_employee)
        print(f"Added employee: {new_employee}")

    def remove_employee(self, name):
        for employee in self.employees:
            if employee.name == name:
                self.employees.remove(employee)
                print(f"Removed employee: {employee}")
                return
        print(f"Employee with name {name} not found.")

    def display_employees(self):
        if not self.employees:
            print("No employees to display.")
            return
        print("Employee List:")
        for employee in self.employees:
            print(employee)

# Example usage
ems = EmployeeManagementSystem()
ems.add_employee("Alice", "Developer")
ems.add_employee("Bob", "Designer")
ems.display_employees()
ems.remove_employee("Alice")
ems.display_employees()


def calculator(a, b, operator):
    try:
        if operator == '+':
            return a + b
        elif operator == '-':
            return a - b
        elif operator == '*':
            return a * b
        elif operator == '/':
            return a / b
        else:
            return "Invalid operator"
    except ZeroDivisionError:
        return "Error: Division by zero"
    except Exception as e:
        return f"Error: {str(e)}"


# Test the calculator function
num1 = 10
num2 = 5
print("Addition:", calculator(num1, num2, '+'))

# Age Calculator using Tkinter
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

def calculate_age():
    try:
        birth_year = int(entry_year.get())
        birth_month = int(entry_month.get())
        birth_day = int(entry_day.get())
        birth_date = datetime(birth_year, birth_month, birth_day)
        today = datetime.today()
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
        messagebox.showinfo("Age", f"Your age is: {age} years")
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter valid numbers for year, month, and day.")

root = tk.Tk()
root.title("Age Calculator")

tk.Label(root, text="Enter your birth year:").grid(row=0, column=0)
entry_year = tk.Entry(root)
entry_year.grid(row=0, column=1)

tk.Label(root, text="Enter your birth month:").grid(row=1, column=0)
entry_month = tk.Entry(root)
entry_month.grid(row=1, column=1)

tk.Label(root, text="Enter your birth day:").grid(row=2, column=0)
entry_day = tk.Entry(root)
entry_day.grid(row=2, column=1)

tk.Button(root, text="Calculate Age", command=calculate_age).grid(row=3, column=0, columnspan=2)

# Uncomment the following line to run the GUI when this script is executed
# root.mainloop()