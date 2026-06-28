def gcd(n1,n2,n3):
    small=n1 if n1<n2 and n2<n3 else n3
    res=1
    for i in range(1,small+1):
        if n1%i==0 and n2%i==0 and n3%i==0:
            res=i
    return res
print(gcd(48,16,18))