from student import Student

student=[
    Student("venkat",9,20),
    Student("vasanth",9,21)
]

print(student[0].name)

for i in student:
    print(i.name,end=" ")
    print(i.gpa)