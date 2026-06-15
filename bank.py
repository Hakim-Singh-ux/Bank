import random
import math

class BankAccount:
    def __init__(self, bal):
        self.__A_num = random.randint(100000, 999999)  # auto account number
        self.__bal = bal

    def __validate_amount(self, amount):
        if amount > 0:
            return True
        else:
            return False

    def getter(self):
        print('Account Number:', self.__A_num)
        print("Current Balance:", self.__bal)

    def setter(self, amount):
        try:
            if self.__validate_amount(amount):
                self.__bal += amount
                print('Updated Balance:', self.__bal)
            else:
                print('Amount must be positive!')
        except:
            print('Please Provide Valid Input')

    def simple_interest(self, rate, time):
        si = math.floor((self.__bal * rate * time) / 100)
        print(f"Simple Interest: {si}")
        print(f"Total Amount: {self.__bal + si}")

    def account_type(self):
        print("Account Type: Single")