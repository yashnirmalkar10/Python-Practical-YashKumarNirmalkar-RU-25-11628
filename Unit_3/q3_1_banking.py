# Name: Yash Kumar Nirmalkar
# Roll Number (ERP): RU-25-11628
# Section: B
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.1 - Multi-Account Banking Application

from datetime import datetime


class BankAccount:
    total_accounts = 0          # class variable
    interest_rate = 4.0         # class variable (% per annum)

    def __init__(self, account_number, holder, opening_balance=0.0):
        self._account_number = account_number     # protected
        self.holder = holder
        self.__balance = float(opening_balance)   # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ---- encapsulated access ----
    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    def _log(self, kind, amount):
        stamp = datetime.now().strftime("%H:%M:%S")
        self.history.append(f"[{stamp}] {kind:<12} {amount:>10.2f}  Bal: {self.__balance:.2f}")

    # ---- operations ----
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:               # overdraft protection
            raise ValueError(f"Insufficient funds! Balance is {self.__balance:.2f}.")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = self.history[-1].replace("WITHDRAW", "TRANSFER OUT")
        other.history[-1] = other.history[-1].replace("DEPOSIT", "TRANSFER IN")

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100 / 12
        self.__balance += interest
        self._log("INTEREST", interest)

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and len(number) == 8

    def __str__(self):
        return f"{self._account_number} | {self.holder:<10} | Balance: {self.__balance:.2f}"


def get_account(accounts, prompt):
    number = input(prompt).strip()
    if number not in accounts:
        raise KeyError("Account not found.")
    return accounts[number]


def main():
    accounts = {}
    while True:
        print("\n=== BANK MENU ===")
        print("1.Create  2.Deposit  3.Withdraw  4.Transfer  5.Statement  "
              "6.Change interest rate  7.Credit interest  8.List all  0.Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                number = input("New 8-digit account number: ").strip()
                if not BankAccount.validate_account_number(number):
                    print("Invalid account number (need exactly 8 digits).")
                    continue
                if number in accounts:
                    print("Account already exists.")
                    continue
                name = input("Holder name: ").strip()
                opening = float(input("Opening balance: "))
                accounts[number] = BankAccount(number, name, opening)
                print("Account created.")
            elif ch == "2":
                acc = get_account(accounts, "Account no: ")
                acc.deposit(float(input("Amount: ")))
                print("Deposited. New balance:", acc.get_balance())
            elif ch == "3":
                acc = get_account(accounts, "Account no: ")
                acc.withdraw(float(input("Amount: ")))
                print("Withdrawn. New balance:", acc.get_balance())
            elif ch == "4":
                src = get_account(accounts, "From account: ")
                dst = get_account(accounts, "To account  : ")
                src.transfer(dst, float(input("Amount: ")))
                print("Transfer successful.")
            elif ch == "5":
                acc = get_account(accounts, "Account no: ")
                print(f"Statement for {acc.holder}:")
                for line in acc.history:
                    print("  ", line)
            elif ch == "6":
                BankAccount.set_interest_rate(float(input("New rate %: ")))
                print("Interest rate is now", BankAccount.interest_rate, "%")
            elif ch == "7":
                acc = get_account(accounts, "Account no: ")
                acc.add_interest()
                print("Monthly interest credited. Balance:", round(acc.get_balance(), 2))
            elif ch == "8":
                for acc in accounts.values():
                    print(" ", acc)
                print(f"Total accounts: {BankAccount.total_accounts} | "
                      f"Interest rate: {BankAccount.interest_rate}%")
            elif ch == "0":
                print("Thank you for banking with us.")
                break
            else:
                print("Invalid choice.")
        except (ValueError, KeyError) as err:
            print("Error:", err.args[0] if err.args else err)


if __name__ == "__main__":
    main()
