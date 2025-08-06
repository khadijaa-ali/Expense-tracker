import pandas as pd 
import os 
filename="expenses.csv"
if os.path.exists("expenses.csv"):
    df=pd.read_csv("expenses.csv")
    print("loading existing Data")
else:
    df = pd.DataFrame(columns=["Date", "Category", "Amount", "Description"])
    print("No existing file found. Starting a new expense tracker.")
while True:
    print("\n----Expense Tracker----")
    print("1) Add Expense")
    print("2) View All Expenses")
    print("3) Filter Expenses by Category")
    print("4) Exit")
    choice=input("Enter you Choice:")
    if choice == "1":
        date= input("Enter Date:")
        category=input('Enter Category:')
        amount = float(input("Enter Amount:"))
        description=input("Enter a Description")
        new=pd.DataFrame([{
            "Date" : date ,
            "Category": category,
            "Amount" : amount,
            "Description" : description
        }])
        df = pd.concat([df, new], ignore_index=True)
        print("Expense added!")
    elif choice == "2":
        print("\n All Expenses")
        print(df)
    elif choice == "3":
        category=input("Enter category to filter:")
        filtered= df[df["Category"].str.lower()==category.lower()]
        print("filtered Expenses")
        print(filtered if not filtered.empty else "No records Found")
    elif choice == "4":
        df.to_csv("expenses.csv" , index=False)
        print("Data is SaVed")
        break
    else:
        print("Invalid , Try again")


        


