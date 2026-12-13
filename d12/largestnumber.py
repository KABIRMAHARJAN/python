def max(a,b,c):
    if(a>b and a>c):
        print(a,"is largest number")
    elif(b>c):
        print(b,"is largest number")
    else:
        print(c,"is largest number")

n1=int(input("Enter first number: "))
n2=int(input("Enter second number: "))
n3=int(input("Enter third number: "))

max(n1,n2,n3)