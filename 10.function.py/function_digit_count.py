def digit_count(num):
    res=0
    while (num!=0):
        digit=num%10
        res=res+1
        num=num//10
    return res
print(digit_count(56789))