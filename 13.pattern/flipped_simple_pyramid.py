for row in range(1,6):
    for col in range(1,6):
        if col>=6-row:
         print("*",end=" ")
        else:
           print(" ",end=" ")
    print()