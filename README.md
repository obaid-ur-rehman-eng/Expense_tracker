# Expense Tracker

A simple expense tracker I made in Python. It runs in the terminal and saves everything in a CSV file, so your expenses are still there the next time you open it.

## What it can do
- Add an expense with a category, amount and note
- Show all expenses in a list
- Show the total amount spent
- Show how much was spent in each category
- Delete an expense

## How to run
You need Python 3. Run:

    python main.py

Then choose an option from the menu. The program creates `expenses.csv` by itself the first time you add an expense.

## Example
Spending by category:

    food: Rs 500
    transport: Rs 200

## What I learned
I learned how to save data in a CSV file and load it back, so the expenses are still there when I open the program again. I used a dictionary to add up the spending in each category, and `sorted` to show the biggest category first. I also practiced splitting the program into small functions and checking user input, like an empty category or a wrong amount, so the program does not crash.