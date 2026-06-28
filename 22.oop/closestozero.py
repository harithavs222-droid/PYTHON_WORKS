class ClosestZero:


    def solution(self,arr):

            closest=arr[0]

            for num in arr:

                if abs(num)<abs(closest):

                    print(abs(closest))

                else:
                    print(closest)




cls = ClosestZero()
cls.solution([-1,1,2,3,4,])