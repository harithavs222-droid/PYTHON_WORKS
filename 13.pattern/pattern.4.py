for row in range(1,4):
    for col in range(1,5):
        if col%2==0:
            print("#",end="\t")
        else:
            print("@",end="\t")
    print()