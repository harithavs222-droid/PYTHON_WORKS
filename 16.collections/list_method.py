orders=["tea","coffee","juice"]

# append ,add object last

orders.append("fried rice")

print(orders)

#insert,add object specified index

orders.insert(2,"idli")
print(orders)

# pop, remove the element specified index or remove last index

orders.pop(2)
print(orders)

# remove first occurance of element
orders.remove("tea")
print(orders)

# pos

pos=orders.index("coffee")
print(pos)

#count

frequency=orders.count("juice")
print(frequency)

#reverse,revers the list
orders.reverse()
print(orders)

# sort , in alphabetic order,or number based
orders.sort()
print(orders)

#sort decending order
orders.sort(reverse=True)
print(orders)