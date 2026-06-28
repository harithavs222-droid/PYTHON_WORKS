arr=[2,3,4,5]

target=8

for num in arr:                     #2 nd,solution
    difference=target-num
    if difference in arr and difference!=num:
        print(difference,num)

