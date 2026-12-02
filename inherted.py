# simple inheritances

# Base class


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes Sound  ")


# Derived
class Dog(Animal):
    def speak(self):
        print(f"{self.name}")


# Create an Instance of Animal

animal = Animal("Generic Animal ")
animal.speak()


dog = Dog("bunny")
dog.speak()


# Python focuses on what an object can do rather than its exact class.
class Dog:
    def sound(self):
        print("Bark")


class Cat:
    def sound(self):
        print("Meow")


def make_sound(animal):
    animal.sound()


make_sound(Dog())
make_sound(Cat())
