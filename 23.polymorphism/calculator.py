class Calculator:

    def eval(self,*args,**kwargs):

        if kwargs["operand"]=="+":

            print(sum(args))

        elif kwargs["operand"]=="*":
            result=1

            for num in args:

                result=result*num

                print(result)


        elif kwargs["operand"]=="min":

            print(min(args))


        elif  kwargs["operand"]=="max":

            print(max(args))


cal_instance=Calculator
cal_instance.eval(10,20,30,40,operand="+")
cal_instance.eval(10,20,30,40,operand="*")
cal_instance.eval(10,20,30,40,operand="min")
cal_instance.eval(10,20,30,40,operand="max")