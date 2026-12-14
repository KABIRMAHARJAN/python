def getmarks():
    m1=int(input("Enter marks of first subject: "))
    m2=int(input("Enter marks of second subject: "))
    m3=int(input("Enter marks of third subject: "))
    return m1,m2,m3

def totalmarks(a,b,c):
    return a+b+c

def averagemarks(a,b,c):
    return totalmarks(a,b,c)/3

def result(avg):
    if avg>=80:
        return "Distinction"
    elif avg>=60:
        return "First division"
    elif avg>=40:
        return "Second division"
    else:
        return "Fail"


a,b,c=getmarks()
print("The total marks is ",totalmarks(a,b,c))
avg=averagemarks(a,b,c)
print(f"The average marks is {avg:.2f}")
print("The result is",result(avg))