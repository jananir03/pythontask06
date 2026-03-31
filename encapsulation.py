class User :

    def __init__(self):
        self.user_name = None # Private
        self.pwd = None # Private

    def set_user(self, user_name, pwd):
        self.user_name=user_name
        self.pwd=pwd

    def get_user(self):
        return self.user_name # returns user name, hides password

    def register(self):
        print(f"Registering User: {self.user_name}")

    def login(self) :
        print(f"Logging in: {self.user_name}")


user1=User()
user1.set_user("John","12321")
user1.register()
user1.login()

 

 