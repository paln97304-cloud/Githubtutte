balance=1000
print("Welcome to ATM")
print("1. Balance")
print("2. Withdraw")
print("3. Deposit")
choice=int(input("enter the choice:"))
if choice==1:
    print("Available Balance =", balance)
elif choice==2:
    amount=int(input("enter the amount to withdraw:"))
    balance = balance  + amount   
    print("updated Balance =", balance)
elif choice==3:
    amount=int(input("enter the Withdrawal Amount:"))

    if amount <= balance:
        balance=balance-amount
        print("Please collect your cash")
        print("Remaining balance=",balance)
    else:
        print("Insufficient balance")
else:
    print("Invalid choice")            


        


