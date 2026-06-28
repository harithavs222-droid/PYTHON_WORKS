import random
db_num=random.randint(1,10)

while(True):
    db_user=int(input("enter a number :"))
    if db_num==db_user:
        print("you won")
        break
    print("try again")
 