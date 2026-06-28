def is_prime(num):
    res=True
    for i in range(2,num):
        if num%i==0:
            res=False
            break
    return res
print(is_prime(7))
print(is_prime(6))