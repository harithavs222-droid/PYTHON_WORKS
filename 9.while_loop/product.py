number=123
product=1
while(number!=0):
    last_digit=number%10
    product=product*last_digit
    number=number//10
print(product)
