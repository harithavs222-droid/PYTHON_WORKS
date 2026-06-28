number=int(input("enter a number"))
count=0
while(number!=0):
    digit=number%10
    count=count+1
    number=number//10
total=0
while(number_copy!=0):
    digit=number_copy%10
    expo=digit**count
    total=total+expo
    number_copy=number_copy//10
print(total)
    