
from abc import ABC, abstractmethod

# Abstract class
class Polygon(ABC):

    @abstractmethod
    def get_dimensions(self):
        pass

    @abstractmethod
    def area(self):
        pass


# Derived class Rectangle
class Rectangle(Polygon):

    def get_dimensions(self):
        self.length = float(input("Enter length of rectangle: "))
        self.breadth = float(input("Enter breadth of rectangle: "))

    def area(self):
        return self.length * self.breadth


# Derived class Triangle
class Triangle(Polygon):

    def get_dimensions(self):
        self.base = float(input("Enter base of triangle: "))
        self.height = float(input("Enter height of triangle: "))

    def area(self):
        return 0.5 * self.base * self.height


# Main program
print("RECTANGLE")
r = Rectangle()
r.get_dimensions()
print("Area of Rectangle =", r.area())

print("\nTRIANGLE")
t = Triangle()
t.get_dimensions()
print("Area of Triangle =", t.area())

