" anonymous function with single expression "

cube = lambda n:n**3
print(cube(3))


add=lambda n1,n2:n1+n2
print(add(100,200))


sub=lambda n1,n2:n1-n2
print(sub(100,50))


odd_or_even = lambda num: "even" if num%2==0 else "odd"
print(odd_or_even(5))


square = lambda num:num**2
print(square(10))

max_two = lambda num1,num2: num1 if num1>num2  else num2
print(max_two(10,20))



min_two= lambda num1,num2:min(num1,num2)
print(min_two(10,5))


"or"


min_two = lambda num1,num2: num1 if num1 < num2  else num2

print(min_two(10,4))
