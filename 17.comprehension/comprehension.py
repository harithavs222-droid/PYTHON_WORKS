numbers=[2,3,4,5,6,7,]

squres=[num**2 for num in numbers]
print(squres)

cube =[ num**3 for num in numbers]
print(cube)

add = [ num+2 for num in numbers]
print(add)

evens=[ num for num in numbers if num%2==0]
print(evens)

odd = [num for num in numbers if num%2==1]
print(odd)