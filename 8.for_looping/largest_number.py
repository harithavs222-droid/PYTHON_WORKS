""" display numbers 10 to n even and odd count"""

limit=int(input("enter number"))
even_count,odd_count=0,0
for num in range(10,limit+1):
    if num%2==0:
        even_count=even_count+1
    else:
        odd_count=odd_count+1
print("even count =",even_count,"odd_count=",odd_count)    

