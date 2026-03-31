class User():

    def greet(self):
        print("Welcome User")

class Students(User):

    def greet(self):
        print("Welcome Student")

class Faculty(User):

    def greet(self):
        print("Welcome Faculty")


s = Students()
f = Faculty()
s.greet()
f.greet()
