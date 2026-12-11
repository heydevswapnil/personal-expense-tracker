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
                break
            except ValueError:
                print(" ####### Enter a valid amount #######")
        
        category = input("Enter the category of expense :\n")
        description = input("Enter the description :\n")

        expense1 ={"amount":amount,"category":category,"description":description}

        
        expenses.append(expense1)
        
        print("...EXPENSE ADDED SUCCESSFULLY...\n")

        
        task = input("Do you want to add more expenses ?(y/n): \n").lower()
        while task not in ("y","n"):
            print("\n######INVALID OPERATION######\n")
            print("Choose from y or n \n")
            task = input("Do you want to add expenses ?(y/n): \n").lower()
        
elif task =="n":
    print(". . . NO EXPENSE RECORDED . . .")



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









