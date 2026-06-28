number=234
sum=0
while(number!=0):
    last_digit=number%10
    sqr=last_digit**2
    sum=sum+sqr
    number=number//10
print(sum)