import random
db_num=random.randint(1,10)
attempt=0
while(True):
   db_num=int(input("enter a number :"))
   attempt=attempt+1
   if attempt==3:
      print("attempt failed")
      break
   print("try again")
   