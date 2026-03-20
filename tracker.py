from expense import Expense

def get_total(expenses):
    total = 0
    for expense in expenses:
        total += expense.amount
    return total

def get_by_category(expenses, category):   
    result = []
    for expense in expenses:
        if expense.category == category:
            result.append(expense)

    return result
