# 4. ATM withdrawal
balance = int(input("Balance: "))
withdrawal = int(input("Withdrawal: "))

if withdrawal <= 0:
    print("Invalid amount")
elif withdrawal % 100 != 0:
    print("Amount must be a multiple of 100")
elif withdrawal > balance:
    print("Insufficient balance")
else:
    remaining = balance - withdrawal
    print("Remaining balance:", remaining)