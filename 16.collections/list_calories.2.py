calories=[1200,1500,1700,1800,1900,2100,1900,2000]

for cal in calories:
    print(cal)

print("==============================")

for cal in calories:
    if cal>1500:
        print(cal)

print("===============================")

for cal in calories:
    if cal<1600:
        print(cal)
print("=================================")

for cal in calories:
    if cal>=1500 and cal<=2000:
        print(cal)

print("=============================")



count=0
total=0
for cal in calories:
    count=count+1
    total=total+cal
    average=total/count
print(total)
print(average)