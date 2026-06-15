import os
import sys
import calendar
from datetime import datetime
from bank import BankAccount

print("<--- System Info --->")
print("OS Name:", os.name)
print("Platform:", sys.platform)

print("\n<--- Current Month Calendar --->")
now = datetime.now()
print(calendar.month(now.year, now.month))

print("<--- Creating Bank Account --->")
initial_balance = float(input("Enter initial balance: "))
account = BankAccount(initial_balance)
account.getter()

print("\n<--- Deposit --->")
amount = float(input("Enter amount to deposit: "))
account.setter(amount)

print("\n<--- Simple Interest --->")
rate = float(input("Enter rate of interest: "))
time = float(input("Enter time in years: "))
account.simple_interest(rate, time)


print("\nThank you for using our banking system!")
sys.exit(0)