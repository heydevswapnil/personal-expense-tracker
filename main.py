print(". . . . . . PERSONAL EXPENSE TRACKER . . . . . .")

expenses = []


task = input("Do you want to add expenses ?(y/n): \n").lower()
while task not in ("y","n"):
    print("###### INVALID OPERATION ######\n")
    print("Choose from y or n \n")
    task = input("Do you want to add expenses ?(y/n): \n").lower()

if task == "y": 

    while(task == "y"):

        while True:
            try:
                amount = float(input("Enter the amount of expense :\n"))
                if amount <= 0:
                    print("Amount must be greater than zero !")
                    continue
                break
            except ValueError:
                print(" \n####### Enter a valid amount #######")
        
        category = input("Enter the category of expense :\n").lower()
        description = input("Enter the description :\n")

        expense1 ={"amount":amount,"category":category,"description":description}

        
        expenses.append(expense1)
        
        print("...EXPENSE ADDED SUCCESSFULLY...\n")

        
        task = input("Do you want to add more expenses ?(y/n): \n").lower()
        while task not in ("y","n"):
            print("\n######INVALID OPERATION######\n")
            print("Choose from y or n \n")
            task = input("Do you want to add more expenses ?(y/n): \n").lower()
        
elif task =="n":
    print(". . . NO EXPENSE RECORDED . . .")

print("\n . . . EXPENSES . . . \n")

i = 1
for expense in expenses:
    print("____________________________")
    
    
    print("        Expense ",i)
    print("\nAmount    : Rs", expense["amount"])
    print("Category    : ", expense["category"])
    print("Description : " , expense["description"])
    print("")
    i += 1

print("\n. . . . SUMMARY . . . .\n")

total = 0
count = 0
for expense in expenses:
    total = total + expense["amount"]
    count += 1

print(f"---> TOTAL EXPENSE = Rs {total}")
print(f"---> NUMBER OF EXPENSES = {count}")

if count > 0:
    average = total/count
    print(f"---> AVERAGE OF EXPENSES = RS {average}")
else:
    print("---> AVERAGE OF EXPENSES = RS 0\n")


category_totals = {}

for expense in expenses:
    category = expense["category"]
    amount = expense["amount"]
    if category in category_totals:
        category_totals[category] += amount 
    else:
        category_totals[category] = amount

print("\n . . . CATEGORY WISE EXPENSE . . . ")
for category, amount in category_totals.items():
    print(f"{category.capitalize()}  :  Rs {amount:.2f}")

    














print("\n######## THANKS FOR USING EXPENSE TRACKER ##########")









