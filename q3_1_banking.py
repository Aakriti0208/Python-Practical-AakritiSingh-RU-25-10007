# Name: Aakriti Singh | Roll No: RU-25-10007 | Unit: 3 | Question: 3.1
class BankAccount:
    total_accounts = 0
    interest_rate = 4.0          # percent

    def __init__(self, acc_no, holder, balance=0.0, overdraft_limit=0.0):
        self._acc_no = acc_no                # protected
        self.holder = holder
        self.__balance = balance             # private
        self.overdraft_limit = overdraft_limit
        self.history = [f"Account opened with {balance:.2f}"]
        BankAccount.total_accounts += 1

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if self.__balance - amount < -self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded")
        self.__balance -= amount
        self.history.append(f"Withdrew {amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history.append(f"Transferred {amount:.2f} to {other._acc_no}")
        other.history.append(f"Received {amount:.2f} from {self._acc_no}")

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def is_valid_acc_no(acc_no):
        return acc_no.isdigit() and len(acc_no) == 8

    def __str__(self):
        return f"[{self._acc_no}] {self.holder}: balance {self.__balance:.2f}"


accounts = {}

def get_acc(prompt="Account no: "):
    no = input(prompt).strip()
    if no not in accounts:
        raise KeyError("Account not found")
    return accounts[no]

while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Statement 6.Set interest rate 7.List 8.Exit")
    ch = input("Choice: ").strip()
    try:
        if ch == "1":
            no = input("New 8-digit account no: ").strip()
            if not BankAccount.is_valid_acc_no(no):
                raise ValueError("Account number must be 8 digits")
            if no in accounts:
                raise ValueError("Account already exists")
            accounts[no] = BankAccount(no, input("Holder name: "), float(input("Opening balance: ")),
                                       float(input("Overdraft limit: ")))
        elif ch == "2":
            get_acc().deposit(float(input("Amount: ")))
        elif ch == "3":
            get_acc().withdraw(float(input("Amount: ")))
        elif ch == "4":
            src = get_acc("From account: "); dst = get_acc("To account: ")
            src.transfer(dst, float(input("Amount: ")))
        elif ch == "5":
            acc = get_acc(); print(acc); print(*acc.history, sep="\n")
        elif ch == "6":
            BankAccount.set_interest_rate(float(input("New rate %: ")))
        elif ch == "7":
            print(*accounts.values(), sep="\n")
            print(f"Total accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
        elif ch == "8":
            break
        else:
            print("Invalid choice")
    except (ValueError, KeyError) as e:
        print("Error:", e)
