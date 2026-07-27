class User:
    country = " Israel "

    def __init__(self,username,age):
        self.username = username
        self.age = age

user1 = User ("David Abramov", 19)
user2 = User("Alex Davidov" , 20)
user3 = User("Dora Shamilov" ,18)
User.country = "Canada"
print (user1.country)
print (user2.country)
print (user3.country)