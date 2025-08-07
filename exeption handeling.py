#exeption handeling
#activity 1
try:
    number = int(input("enter a number:"))
    print("the numberenteredis", number)
    
except ValueError as ex:
    print("exeption:",ex)
    
