print(". . . . . PERSONAL EXPENSE TRACKER . . . . .")

expenses = []
task = input("Do you want to add expenses ?(y/n): \n").lower()


while(task == "y"):

    amount = float(input("Enter the amount of expense :\n"))
    category = input("Enter the category of expense :\n")
    description = input("Enter the description :\n")

    expense1 ={"amount":amount,"category":category,"description":description}

    expenses.append(expense1)

    task = input("Do you want to add more expenses ?(y/n): \n")


print(expenses)



