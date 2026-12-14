# def greet(name ="STUDENT"):
#     print("Welcome",name)

# greet("kabir")
# greet()
# greet("nigga")

# def student_info(name,age,course):
#     print(name,age,course)
# student_info(age=19,name="Kabir",course="BSC.CSIT")

# def calculate_sum(*numbers):
#     sum = 0
#     for n in numbers:
#         sum += n
#     print(sum) 

# calculate_sum(1,2,3)
# calculate_sum(2,3,4,5)
# calculate_sum(5,6,7,4,4,2)

# def calculate_average(*marks):
#     return calculate_total(*marks)/len(marks)

# def calculate_total(*marks):
#     total =0
#     for n in marks:
#         total+=n
#     return total


# marks=input("Enter marks of students: ").split()
# marks=[int(n) for n in marks]

# print("total marks: ",calculate_total(*marks))
# print("average marks: ",calculate_average(*marks))

# def calculate_average(*marks):
#     return calculate_total(*marks)/len(marks)

# def calculate_total(*marks):
#     total =0
#     for n in marks:
#         total+=n
#     return total

# marks=[60,70,80]
# print("total marks: ",calculate_total(*marks))
# print("average marks: ",calculate_average(*marks))

def my_function(title, *args, **kwargs):
  print("Title:", title)
  print("Positional arguments:", args)
  print("Keyword arguments:", kwargs)

my_function("User Info", "Emil", "Tobias", age = 25, city = "Oslo")