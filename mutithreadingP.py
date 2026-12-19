
import threading
import time

class BankAccount:
    def __init__(self, balance):
        self.balance = balance
        self.lock = threading.Lock()

    def deposit(self, amount):
        with self.lock:
            print(threading.current_thread().name, "depositing", amount)
            self.balance += amount
            print("Balance:", self.balance)

    def withdraw(self, amount):
        with self.lock:
            print(threading.current_thread().name, "withdrawing", amount)
            if self.balance >= amount:
                self.balance -= amount
                print("Balance:", self.balance)
            else:
                print("Insufficient balance")

    def display_balance(self):
        with self.lock:
            print("Final Balance:", self.balance)


account = BankAccount(10000)

t1 = threading.Thread(target=account.deposit, args=(2000,), name="Thread 1")
t2 = threading.Thread(target=account.withdraw, args=(3000,), name="Thread 2")
t3 = threading.Thread(target=account.deposit, args=(1500,), name="Thread 3")

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

account.display_balance()
