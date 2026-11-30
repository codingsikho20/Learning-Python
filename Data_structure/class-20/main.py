class Factory:
    a = "hello I am an attribute"
    def hello(s):
        print("hello i am a method")

obj = Factory() # obj becomes an object who can accese anything inside the class tilll now

obj2 = Factory()

print(obj.a)
obj.hello()
