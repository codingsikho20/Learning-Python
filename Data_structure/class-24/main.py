class Animal:
    __name = "Lion" # private class attribute
    def speak(self):
        print("Hello I will speak")

class Human(Animal):
    def say(self):
        print(f"Hello my name is {super().__name}") # accessing private class attribute of parent class

obj = Human()
obj.say()