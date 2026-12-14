def student_info(**a):
    for x,y in a.items():
        print(x,":",y)

student_info(
    name="Ram",
    age=19,
    course="BSc CSIT",
    semester=3
)