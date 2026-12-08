class Animal: # parent class
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def info(self):
        print(f"Your name is {self.name} and your age is {self.age}")

class Human(Animal): # child class
    def __init__(self,name,age,number,group):
        super().__init__(name,age)
        self.number = number
        self.group = group

class Robots(Human):
    def __init__(self,name,age,number,group,IEMI):
        super().__init__(name,age,number,group)
        self.IEMI = IEMI

        

obj = Animal("Lion",12)
obj2 = Human("Manish",24,9907666412,"B+")
obj3 = Robots("Robo",3,9876543210,"A+",123456789012345)
obj2.info()
obj3.info()