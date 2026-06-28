expenses=[870,670,780,1200,1300,1400,870]
total=0
for exp in expenses:
    total=total+exp
    print("exp",total)
    avg=total/len(expenses)
print("average",avg)

if exp>avg:
    print("expensess greater than expensess")


costly_exp=expenses[0]

for exp in expenses:

    if costly_exp>exp:

        costly_exp=exp
print("costly expensess",costly_exp)

min_exp=expenses[0]

for exp in expenses:

    if exp<min_exp:

        min_exp=exp
print("minimum expenses",min_exp)
