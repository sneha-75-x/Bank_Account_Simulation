class BankAccount:
    def __init__(self,account_holder,initial_balance=0):
        self.account_holder = account_holder
        self.__balance = 10000
        self.transaction_history = []
        pass

    def deposit(self,amount):
        if amount > 0:
            self.__balance= self.__balance + amount
            self.transaction_history.append(f"Deposited: ${amount}")
        else:
            print('Invalid deposite amount')   


    def withdraw(self,amount):
        if amount > 0:
            if self.__balance >= amount:
                self.__balance = self.__balance - amount
                self.transaction_history        

    def check_balance(self):
        print(f"Current balance: ${self.__balance}")
                

    def display_transaction_history(self):
        print('the transaction history:')
        for transaction in self.transaction_history:
            print(transaction)    
            print('Existing transactions:')




# 🔹 Main Menu Program
def main():
    name = input("Enter account holder name: ")
    account = BankAccount(name)

    while True:
        print("\n--- Bank Account Menu ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Transaction History")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            amount = float(input("Enter amount to deposit: "))
            account.deposit(amount)

        elif choice == "2":
            amount = float(input("Enter amount to withdraw: "))
            account.withdraw(amount)

        elif choice == "3":
            account.check_balance()

        elif choice == "4":
            account.display_transaction_history()

        elif choice == "5":
            print("Thank you for banking with us!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
