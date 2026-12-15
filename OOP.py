import random

class Student:
    def __init__(self,name,age,grade,gpa):
        self.name = name
        self.age = age
        self.grade = grade
        self.gpa = gpa

    def displayStudent(self):
        print(f"The student's name is {self.name}, the student is in grade {self.grade}, the student is {self.age} years old, and their GPA is {self.gpa}")

    def equals(self, other):
        return self.age == other.age and self.grade == other.grade and self.gpa == other.gpa

class NinthGradeStudentWithFavoriteClass(Student):
    def __init__(self,name,age,gpa,favoriteClass):
        super().__init__(name,age,9,gpa)
        self.favoriteClass = favoriteClass

    def displayStudent(self):
        super().displayStudent()
        print("Their favorite class is: "+self.favoriteClass)

students = []
for i in range(100):
    students.append(NinthGradeStudentWithFavoriteClass("john", random.randint(5,18), random.randint(0,4),"Math"))

for student in students:
    student.displayStudent()