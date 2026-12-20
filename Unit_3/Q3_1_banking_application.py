# Name       : Aditya Kumar
# Roll No    : ERP : RU-25-11745
# Unit       : 3 - Object-Oriented Programming in Python
# Question   : 3.1 - Multi-Account Banking Application
from datetime import datetime


class BankAccount:
    total_accounts = 0            # class variables
    interest_rate = 4.0           # percent per annum
    OVERDRAFT_LIMIT = 0.0         # no overdraft: balance can't go below minimum
    MIN_BALANCE = 500.0

    def __init__(self, account_no, holder, opening_balance=0.0):
        if not BankAccount.validate_account_no(account_no):
            raise ValueError("Account number must be exactly 10 digits.")
        if opening_balance < BankAccount.MIN_BALANCE:
            raise ValueError(f"Opening balance must be at least {BankAccount.MIN_BALANCE:.2f}")
        self._account_no = account_no            # protected
        self.holder = holder
        self.__balance = float(opening_balance)  # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ----- helpers -----
    def _log(self, kind, amount, note=""):
        stamp = datetime.now().strftime("%d-%b-%Y %H:%M:%S")
        self.history.append(f"{stamp} | {kind:<12}| {amount:>10.2f} | Bal: {self.__balance:>10.2f} {note}")

    @property
    def account_no(self):
        return self._account_no

    def get_balance(self):
        return self.__balance

    # ----- operations -----
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if self.__balance - amount < BankAccount.MIN_BALANCE - BankAccount.OVERDRAFT_LIMIT:
            raise ValueError(f"Overdraft protection: must maintain min balance of {BankAccount.MIN_BALANCE:.2f}")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        other.deposit(amount)
        self._log("TRANSFER-OUT", amount, f"-> {other.account_no}")
        other._log("TRANSFER-IN", amount, f"<- {self.account_no}")

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100 / 12
        self.__balance += interest
        self._log("INTEREST", interest)
        return interest

    @classmethod
    def set_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_no(acc_no):
        return isinstance(acc_no, str) and acc_no.isdigit() and len(acc_no) == 10

    def __str__(self):
        return f"[{self._account_no}] {self.holder:<15} Balance: {self.__balance:>10.2f}"


def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Enter a valid number.")


def find(accounts, prompt="Account number: "):
    acc = accounts.get(input(prompt).strip())
    if acc is None:
        print("  Account not found.")
    return acc


def main():
    accounts = {}
    while True:
        print("\n=== BANKING MENU ===")
        print("1. Create account    2. Deposit        3. Withdraw")
        print("4. Transfer          5. Statement      6. Add monthly interest")
        print("7. Change interest rate   8. List accounts   0. Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                no = input("New 10-digit account number: ").strip()
                name = input("Holder name: ").strip()
                if no in accounts:
                    print("  Account already exists.")
                    continue
                accounts[no] = BankAccount(no, name, get_float("Opening balance: "))
                print("  Account created.")
            elif ch in {"2", "3", "5", "6"}:
                acc = find(accounts)
                if not acc:
                    continue
                if ch == "2":
                    acc.deposit(get_float("Amount: "))
                    print("  Deposited. New balance:", acc.get_balance())
                elif ch == "3":
                    acc.withdraw(get_float("Amount: "))
                    print("  Withdrawn. New balance:", acc.get_balance())
                elif ch == "5":
                    print(f"\n--- Statement for {acc.holder} ({acc.account_no}) ---")
                    print("\n".join(acc.history))
                else:
                    print(f"  Interest credited: {acc.add_interest():.2f}")
            elif ch == "4":
                src = find(accounts, "From account: ")
                dst = find(accounts, "To account  : ")
                if src and dst:
                    src.transfer(dst, get_float("Amount: "))
                    print("  Transfer successful.")
            elif ch == "7":
                BankAccount.set_interest_rate(get_float("New annual rate (%): "))
                print("  Rate updated to", BankAccount.interest_rate)
            elif ch == "8":
                for a in accounts.values():
                    print(" ", a)
                print(f"  Total accounts: {BankAccount.total_accounts} | Rate: {BankAccount.interest_rate}%")
            elif ch == "0":
                print("Thank you for banking with us!")
                break
            else:
                print("  Invalid choice.")
        except ValueError as e:
            print("  Error:", e)


if __name__ == "__main__":
    main()
