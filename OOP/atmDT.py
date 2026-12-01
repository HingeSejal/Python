
from decimal import Decimal, InvalidOperation

class ATM:

    def __init__(self):
        self.pin = "123"
        self.balance = Decimal("0.00")
        self.menu()

    # Main menu
    def menu(self):

        while True:

            user_input = input("""
            ===== WELCOME TO ATM =====

            1. Create / Change PIN
            2. Deposit
            3. Withdraw
            4. Check Balance
            5. Exit

            Enter your choice: """)

            if user_input == "1":
                self.create_pin()

            elif user_input == "2":
                self.deposit()

            elif user_input == "3":
                self.withdraw()

            elif user_input == "4":
                self.check_balance()

            elif user_input == "5":
                print("Thank you for using our ATM!")
                break

            else:
                print("Invalid option! Please select between 1 and 5.")

    # Verify existing PIN
    def verify_pin(self):

        entered_pin = input("Enter your current PIN: ")

        if entered_pin == self.pin:
            print("PIN verified successfully!")
            return True

        else:
            print("Incorrect PIN!")
            return False

    # Create or change PIN
    def create_pin(self):

        print("\n--- Change PIN ---")

        if not self.verify_pin():
            return

        new_pin = input("Enter your new PIN: ")

        if not new_pin.isdigit() or len(new_pin) != 4:
            print("PIN must contain exactly 4 digits.")
            return

        confirm_pin = input("Confirm your new PIN: ")

        if new_pin == confirm_pin:

            self.pin = new_pin
            print("PIN changed successfully!")

        else:
            print("PIN confirmation does not match. PIN unchanged.")

    # Deposit money
    def deposit(self):

        print("\n--- Deposit Money ---")

        if not self.verify_pin():
            return

        try:
            amount = Decimal(input("Enter amount to deposit: "))

            if not amount.is_finite() or amount <= 0:
                print("Please enter a valid positive amount.")
                return

            self.balance += amount

            print(f"Successfully deposited: Rs. {amount:.2f}")
            print(f"Available balance: Rs. {self.balance:.2f}")

        except InvalidOperation:
            print("Invalid amount! Please enter numbers only.")

    # Withdraw money
    def withdraw(self):

        print("\n--- Withdraw Money ---")

        if not self.verify_pin():
            return

        try:
            amount = Decimal(input("Enter amount to withdraw: "))

            if not amount.is_finite() or amount <= 0:
                print("Please enter a valid positive amount.")

            elif amount > self.balance:
                print("Insufficient balance!")

            else:
                self.balance -= amount

                print(f"Successfully withdrawn: Rs. {amount:.2f}")
                print(f"Remaining balance: Rs. {self.balance:.2f}")

        except InvalidOperation:
            print("Invalid amount! Please enter numbers only.")

    # Check account balance
    def check_balance(self):

        print("\n--- Balance Enquiry ---")

        if not self.verify_pin():
            return

        print(f"Your current balance is: Rs. {self.balance:.2f}")


# Create ATM object
f1 = ATM()
