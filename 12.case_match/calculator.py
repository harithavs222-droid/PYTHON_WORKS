number1=int(input("enter 1st number :"))
number2=int(input("enter 2nd numner"))
operation=input("enter operation ,+,-,%,/    :")
match operation:
    case"+" :print(number1,"+",number2,"=",number1+number2)
    case "-":print(f"{number1}-{number2}= {number1-number2}")
    case "%":print(f"{number1}%{number2}= {number1%number2}")
    case "/":print(f"{number1}/{number2}= {number1/number2}")
    case _:print("INVALID")
    

