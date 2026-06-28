num=int(input("enter a number"))
if num %15 == 0:
    print("ping pong")
elif num%5==0:
    print("pong")
elif num%3==0:
    print("ping")
else:
    print("invalid number")
    