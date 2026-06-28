num1=48
num2=8
num3=16
smallest_num=num1 if num1<num2 and num2<num3 else num3
gcd=1
for i in range(1,smallest_num+1):
    if num1%i==0 and num2%i==0 and num3%i==0:
        gcd=i
print(gcd)
        

        #min (num1,num2,num3)