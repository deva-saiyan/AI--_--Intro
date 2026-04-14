class Bank:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        self.menu()

    def menu(self):
        while True:
            print(f"\nWelcome\nName: {self.name}\nBalance: {self.balance}")
            operation = input("Your choice (credit, debit, quit): ").lower()

            if operation == "credit":
                self.credit()
            elif operation == "debit":
                self.debit()
            elif operation == "quit":
                print("Thank you for banking with us!")
                break
            else:
                print("Invalid choice. Try again.")

    def credit(self):
        amount = int(input("Enter a credit amount: "))
        self.balance += amount
        print(f"Amount credited successfully! New balance: {self.balance}")

    def debit(self):
        amount = int(input("Enter a debit amount: "))
        if amount <= self.balance:
            self.balance -= amount
            print(f"Amount debited successfully! New balance: {self.balance}")
        else:
            print("Insufficient balance!")


# Start program
india = Bank("Deva", 100)
