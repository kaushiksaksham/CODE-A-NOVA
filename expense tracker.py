def show_menu():
    print("\n--- EXPENSE TRACKER ---")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total by Category")
    print("4. Exit")

def main():
    # A list to store our expense dictionaries
    expenses = []

    while True:
        show_menu()
        choice = input("Select an option: ")

        # 1. ADD EXPENSE
        if choice == '1':
            item = input("What did you buy? ")
            amount = float(input("How much did it cost? "))
            category = input("Category (Food, Transport, Fun, etc.): ")
            
            # Create a dictionary for this specific expense
            entry = {
                "item": item,
                "amount": amount,
                "category": category.capitalize()
            }
            expenses.append(entry)
            print("Expense recorded!")

        # 2. VIEW ALL
        elif choice == '2':
            print("\n--- ALL EXPENSES ---")
            for e in expenses:
                print(f"{e['item']} | ${e['amount']} | {e['category']}")

        # 3. CATEGORY SUMMARY
        elif choice == '3':
            totals = {} # Dictionary to store category sums
            for e in expenses:
                cat = e['category']
                if cat in totals:
                    totals[cat] += e['amount']
                else:
                    totals[cat] = e['amount']
            
            print("\n--- TOTALS BY CATEGORY ---")
            for cat, total in totals.items():
                print(f"{cat}: ${total}")

        # 4. EXIT
        elif choice == '4':
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()