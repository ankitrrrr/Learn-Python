# Create a class ‘pets’ from a class ‘Animal’ and further create class ‘dog’ from ‘pets’. Add a method ‘bark’ to class 
# Dog.

class Animals:
    pass

class Pets(Animals):
    pass

class Dog(Pets):
    @staticmethod
    def bark():
        print("Bow Bow")

d=Dog()
d.bark()