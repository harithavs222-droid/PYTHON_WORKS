def max_digit(num):
    res=0
    while (num!=0):
        digit=num%10
        if digit>res:
           res=digit
        num=num//10
    return res
print(max_digit(234))
