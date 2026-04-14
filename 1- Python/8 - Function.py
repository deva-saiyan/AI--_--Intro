def bank(name, balance):
    while True:   # loop until quit
        print(f"\nWelcome\nName - {name}\nBalance - {balance}")

        choice = ['credit', 'debit', 'quit']
        print("Choices:", choice)

        operation = input("Enter a choice: ").lower()

        if operation == 'credit':
            balance = credit(name, balance)
        elif operation == 'debit':
            balance = debit(name, balance)
        elif operation == 'quit':
            print("Thank you! Visit again 🙏")
            break
        else:
            print("Invalid choice, try again.")

def credit(name, balance):
    amount = int(input("Enter amount to credit: "))
    balance += amount
    print(f"Credited {amount}. New Balance = {balance}")
    return balance
    

def debit(name, balance):
    amount = int(input("Enter amount to debit: "))
    if amount > balance:
        print("Insufficient balance ❌")
    else:
        balance -= amount
        print(f"Debited {amount}. New Balance = {balance}")
    return balance


# Run program
bank('deva', 100)
