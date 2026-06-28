def factorial(num):
    res=1
    for num in range(1,num+1):
        res=res*num
    return res
print(factorial(5))