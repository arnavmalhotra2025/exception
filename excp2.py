#activity 2
try:
    num1, num2 = eval(input("enter tow numbers, seperated by a comma :"))
    result = num1/num2
    print("result is", result)

except ZeroDivisionError:
    print("division by zero is error!!")

except SyntaxError:
    print("comma is missing between numbers")
    
except:
    print("wrong input")
    
else:
    print("no exeptions")
    
finally:
    print("this will execute no matter what")
    
