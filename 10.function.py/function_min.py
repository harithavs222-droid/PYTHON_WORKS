def min_digit(num):
    res=num%10
    while(num!=0):
        digit=num%10
        if digit<=res:
            res=digit
        num=num//10
    return res
print(min_digit(234))