
numbers=[10,10,11,12,7,8,9,12,13]

total=0
for num in numbers:
    total=total+num
    mean=total/len(numbers)
print("mean")


numbers.sort()
print(numbers)

length=len(numbers)-1

mid=length//2
print(numbers[mid])

max_frequent_count=numbers.count(numbers[0])

max_frequent_number=numbers[0]

for num in numbers:
    if numbers.count(num) > max_frequent_count:

        max_frequent_count=numbers.count(num)

        max_frequent_number=num
         
print("mode",max_frequent_number)