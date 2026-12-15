# numbers=[2,4,6,8,10]

# result=map(lambda a: a*3 , numbers)

# print(list(result))

# marks = [45, 60, 72, 85, 90]

# result= map(lambda a:a+5,marks)
# print(list(result))

# numbers = [12, 25, 33, 40, 51, 60]

# check=map(lambda a: "EVEN" if a%2==0 else "ODD", numbers)
# print(list(check))

# names = ["ram", "hari", "sita", "gita"]
# uppercase=map(lambda a : a.upper(),names)

# print(list(uppercase))

# n=input("Enter amrks of students: ").split()
# marks=[int(n) for n in n]

# grade=map(lambda a: "A" if a>80 else("B" if a>60 else("C" if a>40 else "F")),marks)
# print(list(grade))

# n=input("Enter 5 integers: ").split()
# numbers=[int(a) for a in n]

# print(numbers)
# print(sum(numbers))

# n=input("Enter 5 numbers: ").split()
# numbers=tuple(int(a) for a in n)
# print(numbers)
# print(max(numbers))

# n=input("Enter 8 numbers").split()
# numbers=set(int(a) for a in n)
# print(numbers)
# print(len(numbers))

info={}
info["name"]=input("enter name: ")
info["age"]=int(input("Enter age: "))
info["semester"]=int(input("enter semester: "))
info["course"]=input("enter your course: ")

print(info)