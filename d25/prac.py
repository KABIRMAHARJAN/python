# number=input("Enter numbers: ").split()
# number=[int(n) for n in number]
# x=iter(number)
# for i in range(3):
#     print(next(x))

# for i in x:
#     print(i)
# class MyNumbers:

#     def __iter__(self):
#         self.x = 1
#         return self

#     def __next__(self):
#         if self.x <= 5:
#             value = self.x
#             self.x += 1
#             return value
#         else:
#             raise StopIteration
# numbers=MyNumbers()
# x=iter(numbers)
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))

# class EvenNumbers():
#     def __iter__(self):
#         self.x=2
#         return self
#     def __next__(self):
#         if self.x<=20:
#             value = self.x
#             self.x+=2
#             return value
#         else:
#             raise StopIteration
# even=EvenNumbers()
# x=iter(even)
# for n in x:
#     print(n)


# class Numbers():
#     def __iter__(self):
#         self.x = 1
#         return self
#     def __next__(self):
#         while self.x<=50:
#             if self.x%5 ==0:
#                 value= self.x
#                 self.x+=1
#                 return value
#             else:
#                 self.x+=1
#         raise StopIteration

# number=Numbers()
# x=iter(number)
# for n in x:
#     print(n)



# class Sqaure():
#     def __iter__(a):
#         a.x=1
#         return a
#     def __next__(a):
#         while a.x<=10:
#             value=a.x**2
#             a.x+=1
#             return value
#         raise StopIteration

# square=Sqaure()
# x=iter(square)
# for n in x:
#     print(n)

class MultiplicationTable():
    def __iter__(self):
        self.x=1
        return self
    def __next__(self):
        if self.x<=10:
            result= f"{n}x{self.x}={n*self.x}"
            self.x+=1
            return result
        raise StopIteration
n=int(input("Enter a number: "))
table=MultiplicationTable()
x=iter(table)
for i in x:
    print(i)










































