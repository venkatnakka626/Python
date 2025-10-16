class Student:
    def __init__(self,name,major,gpa,is_probation):
        self.name=name
        self.major=major
        self.gpa=gpa
        self.is_probation=is_probation
        
from amodule import Question

prompt=[
    "what is my name?\n a)venkat \nb)vasanth \nc)sai\n\n",
    "what is my favourite hobby?\n a)gaming \nb)reading \nc)sleeping\n\n"
]    

questions=[
    Question(prompt[0],"a"),
    Question(prompt[1],"a")
]

def run_test(questions):
    score=0
    for question in questions:
        answer=input(question.prompt)
        # print(answer)
        if answer == question.answer:
            score+=1
    # print("you got"+str(score)+"/"+str(len(questions))+"correct")       

# run_test(questions)            

for i in questions:
    print(i.prompt,end=" ")
    # print(i.answer)

# a= "hi broo your name"

# b=input(a)
# print(b)  