expenses =[]

def load_expenses():
    try:

        with open("expenses.txt", "r") as file:

            for line in file:
                expense = int(line)
                expenses.append(expense)

    except FileNotFoundError:
        print("No expense file found. Starting fresh.")
        
load_expenses()

def save_expenses():
    with open("expenses.txt", "w") as file:
        for expense in expenses:
            file.write(str(expense)+"\n")


print("Expense Tracker")
def menu():
    choice = int(input("\n 1. Add Expense \n 2. View Expense \n 3. Show Total \n 4. Exit\n"))
    return choice

def add_expense():
    expense=int(input("Enter your expense:"))
    expenses.append(expense)
    save_expenses()
    print("Expense saved")

def show_expense():
    if not expenses:
        print("No expenses recorded.")
        return
    for position,expense in enumerate(expenses,start=1):
        print(f"Expense {position}. {expense}")
    
def show_total():
    print("Total Expenses=",sum(expenses),"\n")
    

while True:   
    choice=menu()
    if choice==1:
        add_expense()
    elif choice==2:
        show_expense()
    elif choice==3:
        show_total()
    elif choice==4:
        print("\nThank you for using Expense Tracker")
        break
    else:
        print("\nInvalid Input")


