class User:
    def __init__(self,name):
        self.name=name

    def register(self):
        print(f"Registering {self.name}")

    def login(self):
        print(f"Logging In {self.name}")

class Student(User): # Child Class 1
    def student_greet(self):
        print("Hello Student")

class Faculty(User): # Child Class 2
    def faculty_greet(self):
        print("Hello Faculty")

class TempFaculty(Faculty):# Multilevel Inheritance
    def tempfaculty_greet(self):
        print("Hello Temp Faculty")


s=Student("Vyshnav")
f=Faculty("Harsha")
t=TempFaculty("Divya")

s.register()
s.login()
s.student_greet()

f.register()
f.login()
f.faculty_greet()

t.register() # inherited from Parent class User through Child class Faculty
t.login() # inherited from User through Faculty
t.faculty_greet()
t.tempfaculty_greet()

