# class Animal:
#     gender = "Male" # class atribute

#     def __init__(self,name,age):
#         self.name = name # instance attribute
#         self.age = age # instance attribute

#     def info(self): # class method
#         print("This is a method")

#     @classmethod
#     def clmethod(cls): # class method
#         print(f"{cls.gender} is your gender")

#     @staticmethod
#     def hello(): # static method
#         print("Hello I am a static method")

# obj = Animal("Lion",12)

# obj.info()

# obj.clmethod()

# obj.hello()

# make a student Regestration system ask name, age, number, blood group

class Regestration:
    def __init__(self,name,age,number,blood):
        self.age = age
        self.name = name 
        self.number = number 
        self.blood = blood 
    
    def info(self):
        print(f"hello your name is {self.name}\nyour age is {self.age}\n your number is {self.number}\nyour blood group is {self.blood}")

student1 = Regestration("Manish",24,9907666412,"B+")
student2 = Regestration("Nandani",22,9907666411,"A+")
student3 = Regestration("Kinsey",23,9907666414,"O-")

student2.info()
student3.info()