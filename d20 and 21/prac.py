# from functools import reduce
# numbers = [10, 20, 30, 40, 50]
# print(reduce(lambda a,b: a+b ,numbers))

# from functools import reduce
# numbers = [5, 12, 8, 20, 3, 15]
# print(reduce(lambda a,b: a if a>b else b,numbers))

# def multiplication(a,b):
#     return a*b
# from functools import reduce 
# numbers = [2, 3, 4, 5]
# print(reduce(multiplication,numbers))

# from functools import reduce
# numbers = [10, 25, 30, 15, 40]
# print(reduce(lambda a,b: a if a<b else b,numbers))

# marks = [45, 78, 92, 35, 88, 60, 95]
# print("marks greater than or euqal to 60:",list(filter(lambda a: a>=60,marks)))
# bonus_marks=list(map(lambda a: a+5,marks))
# print("bonus marks:",bonus_marks)
# from functools import reduce
# print("total bonus marks:",reduce(lambda a,b:a+b,bonus_marks))

# numbers = [2, 4, 6, 8, 10]
# cube_numbers=[n**3 for n in numbers]
# print(cube_numbers)

# numbers = [12, 7, 25, 30, 9, 44, 18, 51, 60]
# new=[n for n in numbers if n>20 and n%2==0 ]
# print(new)

# marks = [35, 78, 45, 90, 28, 65, 82, 50]
# result=["PASS" if n>=40 else "FAIL" for n in marks]
# print(result)

# marks = [35, 78, 92, 28, 65, 40, 88, 15, 95, 55]
# passed = [n for n in marks if n>=40]
# failed=[n for n in marks if n<40]
# bonus_marks=[n+5 for n in marks]
# print("Passed marks: ",passed)
# print("Failed marks:",failed)
# print("Bonus marks:",bonus_marks)

numbers = [5, 12, 18, 23, 30, 7, 44, 51, 60, 9]
even=[n for n in numbers if n%2==0]
square=[n**2 for n in numbers if n>20]
oddeven_check=["EVEN" if n%2==0 else"ODD" for n in numbers]
print(even)
print(square)
print(oddeven_check)
print(sum(numbers))