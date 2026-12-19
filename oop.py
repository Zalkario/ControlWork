from abc import ABC, abstractmethod
import math


class Person:
    def __init__(self):
        self.__age = 0

    def set_age(self, age):
        if age < 0:
            raise ValueError("Возраст не может быть отрицательным")
        self.__age = age

    def get_age(self):
        return self.__age


p = Person()
p.set_age(20)
print(p.get_age())

try:
    p.set_age(-3)
except ValueError as error:
    print(error)

print()


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Я животное"


class Dog(Animal):
    def speak(self):
        return "Гав! Гав!"


class Cat(Animal):
    def speak(self):
        return "Мяу!"


dog = Dog("Бульдозер")
cat = Cat("Мими")
print(dog.name, dog.speak())
print(cat.name, cat.speak())

print()


class Vehicle:
    def move(self):
        return "Транспорт движется"


class Car(Vehicle):
    def move(self):
        return "Машина едет"


class Bicycle(Vehicle):
    def move(self):
        return "Велосипед крутит педали"


def move(vehicle):
    return vehicle.move()


car = Car()
bike = Bicycle()
print(move(car))
print(move(bike))

print()


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return round(math.pi * self.radius ** 2, 2)


rect = Rectangle(8, 6)
circle = Circle(4)
print(rect.area())
print(circle.area())