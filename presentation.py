
from expense import Expense
from tracker import get_total, get_by_category, save_expenses, load_expenses

def show_menu():
    print('''===== EXPENSE TRACKER =====
            1. Add expense
            2. View all expenses
            3. View total
            4. View by category
            5. Exit''')

def add_expense():
    input_name = input("Enter the name: ")

    try:
        input_amount = float(input("Enter the amount: "))

        if input_amount < 0:
            print("Amount could not be negative")
            return None
    except ValueError:
        print("Please enter a valid number")
        return None
    
    input_category = input("Enter the category: ").strip().lower()
    expense = Expense(input_name, input_amount, input_category)
    return expense

def show_all(expenses):
    if not expenses:
        print("No expenses yet")
        return
    for expense in expenses:
        print(expense) 

def show_total(expenses):
    total = get_total(expenses)
    print(f'Total Amount: {total}')

def show_category(expenses):
    input_category = input("Enter the category: ").strip().lower()
    result = get_by_category(expenses, input_category)
    if not result:
        print("No expenses in the category")
        return
    
    for expense in result:
        print(expense)
    

def main():
    expenses = load_expenses("data.txt")

    while True:
        show_menu()
        choice = input("Choose option: ")

        if choice == "1":
            expense = add_expense()
            if expense is not None:
                expenses.append(expense)
                save_expenses(expenses, "data.txt")
                print("Expense added!")

        elif choice == "2":
            show_all(expenses)
        
        elif choice == "3":
            show_total(expenses)
        
        elif choice == "4":
            show_category(expenses)
        
        elif choice == "5":
            print('Exit')
            break
        else:
            print("Enter valid choice")

if __name__ == "__main__":
    main()