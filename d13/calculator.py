def getnumbers():
    a=int(input("Enter first number: "))
    b=int(input("Enter second number: "))
    return a,b
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    if b==0:
        return "not possible!!"
    return a/b

print("SIMPLE CALCULATOR")
print("1.ADD")
print("2.SUBSTRACT")
print("3.MULTIPLY")
print("4.DIVISION")
choice=int(input("enter you choice:"))

match choice:
    case 1:
        a,b=getnumbers()
        print("The addition of",a,"and",b,"is",add(a,b))
    case 2:
        a,b=getnumbers()
        print("The substraction of",a,"and",b,"is",sub(a,b))
    case 3:
        a,b=getnumbers()
        print("The multiplication of",a,"and",b,"is",multiply(a,b))
    case 4:
        a,b=getnumbers()
        print("The division of",a,"and",b,"is",division(a,b))
    case _:
        print("Invalid choice")

