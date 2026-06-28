balance=10000

while(True):
    amount=int(input("enter your amount :"))
    if amount>balance:
        print("insufficient balance")
        break
    balance=balance-amount
    print("print your avail balance",balance)