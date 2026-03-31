class User:
    users_count=0

    def __init__(self, name, pwd):
        self.user_name = name
        self.pwd = pwd
        User.users_count += 1

    def login(self) :
        print(f"Logging in: {self.user_name}")
        return self
    
    def register(self):
        print(f"Registering User: {self.user_name}")
        return self
    
    def greet(self):
        print("Welcome User")
        return self


class Student(User): 

    def greet(self): #overriding
        print("Welcome Student")
        return self
    

class Faculty(User): 

    def greet(self): # overriding
        print("Welcome Faculty")
        return self
    
s1 = Student("Alice", "12345")
s2 = Student("Christy","43178")
f1 = Faculty("Bob", "08761")
f2 = Faculty("Daniel","983412")


# Method chaining
s1.register().greet().login()
s2.register().greet().login()
f1.register().greet().login()
f2.register().greet().login()


# Total users
print("Total Users:", User.users_count)