print(". . . . . PERSONAL EXPENSE TRACKER . . . . .")

expenses = []
valid_operation = True

task = input("Do you want to add expenses ?(y/n): \n").lower()


if task == "y": 

    while(task == "y"):

        amount = float(input("Enter the amount of expense :\n"))
        category = input("Enter the category of expense :\n")
        description = input("Enter the description :\n")

        expense1 ={"amount":amount,"category":category,"description":description}

        
        expenses.append(expense1)
        
        print("...EXPENSE ADDED SUCCESSFULLY...\n")

        
        task = input("Do you want to add more expenses ?(y/n): \n").lower()

        if task not in ("y","n"):
            print("### INVALID OPERATION ###\n -----> Choose from (y or n)\n")
            valid_operation = False
            break
elif task =="n":
    print("")
else:
    print("### INVALID OPERATION ###\n -----> Choose from (y or n)\n")
    valid_operation = False

if valid_operation:
    if not expenses:
        print("No expense Recorded...")
    
    else:
        i = 1
        for expense in expenses:
            print("____________________________")
            
            
            print("        Expense ",i)
            print("\nAmount    : Rs", expense["amount"])
            print("Category    : ", expense["category"])
            print("Description : " , expense["description"])
            print("")
            i += 1
        
        print("\n########THANKS FOR USING EXPENSE TRACKER##########")









