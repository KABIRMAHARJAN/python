# numbers=[10, 15, 20, 25, 30, 35, 40]
# squares={n:n**2 for n in numbers if n%2==0}
# # for n in numbers:
# #     squares[n]=n**2
# print(squares)

# numbers = [2, 3, 4, 5, 6, 7, 8]
# cube={n:n**3 for n in numbers}
# print(cube)

# marks = {
#     "Ram": 85,
#     "Sita": 45,
#     "Hari": 92,
#     "Gita": 35,
#     "Sam": 70
# }
# abovesixty={keys:values for keys,values in marks.items() if values>=60}
# print(abovesixty)

# numbers = [10, 15, 20, 25, 30, 35, 40]
# evenodd={n:"EVEN" if n%2==0 else "ODD" for n in numbers}
# print(evenodd)

# result=[(i,j) for i in range(1,4) for j in range(1,4) if (i+j)%2==0 ]
# print(result)

# mutiplication=[i*j for i in range(1,6) for j in range(1,6) if i*j >10]
# print(mutiplication)

# numbers = [1, 2, 3, 4, 5]
# result=[(i,j**2) for i in numbers for j in numbers if (i+j)%2 ==0]
# print(result)

# numbers = [2, 4, 6, 8, 10]
# result={i:[j for j in numbers if j<i]for i in numbers}
# print(result)

# def count_numbers():
#     for i in range(1,11):
#         yield i

# numbers=count_numbers()

# for i in range(1,11):
#     print(next(numbers))

# numbers=(i**2 for i in range(1,6))
# for i in numbers:
#     print(i)

# even_numbers=(i**2 for i in range(1,21) if i%2==0)
# for n in even_numbers:
#     print(n)

# def even(limit):
#     for i in range(1,limit+1):
#         if i%2==0:
#             yield i


# limit=int(input("Enter the limit: "))
# even_numbers=even(limit)
# for n in even_numbers:
#     print(n)

def student_result(marks):
    for n in marks:
            yield n


marks=input("Ener tha marks of students: ").split()
marks=[int(a) for a in marks]
qualified_marks=(n for n in marks if n>=60)
bonus_marks=[n+5 for n in qualified_marks]

updated_marks=student_result(bonus_marks)
for n in updated_marks:
    print(n)