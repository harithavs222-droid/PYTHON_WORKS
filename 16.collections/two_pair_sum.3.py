arr=[2,3,4,5,6]

arr.sort()

left=0
right=len(arr)-1     
target =  9    

while(left<right):
        cur_sum =arr[left]+arr[right]

        if cur_sum==target:
            
            print(arr[left],arr[right])

            left=left+1

            right=right-1

        elif  cur_sum < target:
            
             left=left+1

        elif cur_sum> target:
            
             right=right-1

            
        