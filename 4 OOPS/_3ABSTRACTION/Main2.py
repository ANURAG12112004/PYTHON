from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass

class Dog(Animal):
    def make_sound(self):
        print("Bark")

class Cat(Animal):
    def make_sound(self):
        print("Meow")

# animal = Animal()  ❌ Cannot create object of abstract class
dog = Dog()
cat = Cat()

dog.make_sound()
cat.make_sound()
