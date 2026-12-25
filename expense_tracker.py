expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        name = input("Expense name: ")
        try:
            amount = float(input("Amount: ₹"))
            if amount <= 0:
                print("Enter a positive amount.")
                continue
            expenses.append((name, amount))
            print("Expense added successfully!")

        except ValueError:
            print("Enter a valid number.")

    elif choice == "2":
        for name, amount in expenses:
            print(f"{name}: ₹{amount:.2f}")

    elif choice == "3":
        total = sum(amount for name, amount in expenses)
        print(f"Total Expense: ₹{total:.2f}")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
