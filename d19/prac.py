# numbers = [10, 15, 20, 25, 30, 35, 40, 45]

# print(list(filter(lambda a: a>25,numbers)))

# numbers = [12, 7, 25, 30, 9, 44, 18, 51, 60]

# print(list(filter(lambda a: a>20 and a%2==0,numbers)))

names = ["Ram", "Alexander", "Sita", "Christopher", "Hari", "Benjamin"]

print(list(filter(lambda a: len(a)>5,names)))