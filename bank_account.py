import random


class BankAccount:
    def __init__(self, full_name: str, account_number: str | None = None, balance: float = 0.0):
        self.full_name = full_name

      
        if account_number is None:
            self.account_number = self._generate_account_number()
        else:
            acct = str(account_number).zfill(8)
            if len(acct) != 8 or not acct.isdigit():
                raise ValueError("account_number must be an 8-digit number (can include leading zeros).")
            self.account_number = acct

        self.balance = float(balance)

    @staticmethod
    def _generate_account_number() -> str:
        return f"{random.randint(0, 99999999):08d}"

    @staticmethod
    def _money(x: float) -> str:
        return f"${x:,.2f}"

    def deposit(self, amount: float) -> None:
        amount = float(amount)
        if amount <= 0:
            print("Deposit amount must be greater than 0.")
            return

        self.balance += amount
        print(f"Amount deposited: {self._money(amount)} new balance: {self._money(self.balance)}")

    def withdraw(self, amount: float) -> None:
        amount = float(amount)
        if amount <= 0:
            print("Withdrawal amount must be greater than 0.")
            return

        if amount > self.balance:
            print("Insufficient funds.")
            # overdraft fee
            self.balance -= 10
            print(f"Overdraft fee charged: {self._money(10)} new balance: {self._money(self.balance)}")
            return

        self.balance -= amount
        print(f"Amount withdrawn: {self._money(amount)} new balance: {self._money(self.balance)}")

    def get_balance(self) -> float:
        print(f"Current balance: {self._money(self.balance)}")
        return self.balance

    def add_interest(self) -> None:
        # monthly interest rate given: 0.083% = 0.00083
        interest = self.balance * 0.00083
        self.balance += interest
        print(f"Interest added: {self._money(interest)} new balance: {self._money(self.balance)}")

    def print_statement(self) -> None:
        last4 = self.account_number[-4:]
        print(self.full_name)
        print(f"Account No.: ****{last4}")
        print(f"Balance: {self._money(self.balance)}")


if __name__ == "__main__":

    acc1 = BankAccount("Joi Anderson")
    acc2 = BankAccount("Alex Kim")
    acc3 = BankAccount("Sam Rivera")

    acc1.deposit(200)
    acc1.withdraw(50)
    acc1.add_interest()
    acc1.print_statement()
    print()

    acc2.withdraw(10)  # should trigger insufficient funds + overdraft fee
    acc2.deposit(100)
    acc2.print_statement()
    print()

    acc3.deposit(500)
    acc3.get_balance()
    acc3.print_statement()
    print()


    mitchell = BankAccount("Mitchell", account_number="03141592")

    mitchell.deposit(400000)
    mitchell.print_statement()
    print()

    mitchell.add_interest()
    mitchell.print_statement()
    print()

    mitchell.withdraw(150)  
    mitchell.print_statement()