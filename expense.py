class Expense:
    def __init__(self, name, amount,  category):
        self.name = name
        self.amount = amount
        self.category = category.strip().lower()

    def get_category(self):
        return self.category
    
    def get_name(self):
        return self.name
    
    def get_amount(self, amount):
        if not isinstance(amount, (int, float)):
            raise TypeError("Enter the valid number")
        
        if amount < 0:
            raise ValueError("The number should not be negative")
        
        return self.amount
    
    def __str__(self):
        return f"Name: {self.name}, Amount: {self.amount}, Category: {self.category}"

def save_expenses(expenses, filename):
    with open(filename, 'w') as file:
        for expense in expenses:
            line = f"{expense.name},{expense.amount},{expense.category}\n"
            file.write(line)

def load_expenses(filename):
    expenses = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                parts = line.strip().split(",")
                name     = parts[0]
                amount   = float(parts[1])
                category = parts[2]
                expenses.append(Expense(name, amount, category))
    except FileNotFoundError:
        print("No saved data found.")
    return expenses