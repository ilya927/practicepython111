#a)
class Student:
    def __init__(self, name, age, subjects):
        self.name = name
        self.age = age
        self.subjects = subjects
    def add_subject(self, subject):
        self.subjects.append(subject)
    def get_info(self):
        return f"{self.name} is {self.age} and studies: {','.join(self.subjects)}"
students = []
alice = Student("Alice", 15, ["Math", "Science"])
ilia = Student("ilia", 15, ["Math", "Science"])
nika = Student("nika", 15, ["Math", "Science"])


students.append(alice)
students.append(ilia)
students.append(nika)

print(len(students))

remove_student = "nika"
for student in students:
    if student.name == remove_student:  
        students.remove(student)
######################

class Astudent(Student):
    def __init__(self, name, age, subjects,grade):
        super().__init__(name, age, subjects)
        self.grade = grade
    def __str__(self):
        return f"{self.name} is {self.age} and studies: {','.join(self.subjects)},grade = {self.grade}"

astudents = []

alice1 = Astudent("Alice", 15, ["Math", "Science"],8)
ilia1 = Astudent("ilia", 15, ["Math", "Science"],9)
nika1 = Astudent("nika", 15, ["Math", "Science"],10)

astudents.append(alice1)
astudents.append(ilia1)
astudents.append(nika1)


grades = {}
for student in astudents:
    grades[student.name] = {"grade": student.grade, "object": student}

for name, info in grades.items():
    print({"name": name, "grade": info["grade"], "object": str(info["object"])})

#####################


shedule = ("Math", "Lunch", "Science", "Gym")
print(shedule[1])
#shedule[1] = "sport"
"""Traceback (most recent call last):
  File "/home/vboxuser/Desktop/codes/homework/hwdjango1/main.py", line 59, in <module>
    shedule[1] = "sport"
    ~~~~~~~^^^
TypeError: 'tuple' object does not support item assignment"""


###############



classes = {"Robotics", "Debate", "Art"}
classes.add("Sports")
classes.add("Art") #dublikati ar iwereba meorejer
print(classes)
print("Art" in classes)
print("Maths" in classes)

morning_classes = {"english","sports","biology"}
afternoon_classes = {"maths","georgian","sports"}
result = morning_classes & afternoon_classes
print(result)