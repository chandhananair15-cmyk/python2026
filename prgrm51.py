
from abc import ABC, abstractmethod

# Abstract class
class Polygon(ABC):

    @abstractmethod
    def get_dimensions(self):
        pass

    @abstractmethod
    def area(self):
        pass


# Rectangle class
class Rectangle(Polygon):

    def get_dimensions(self):
        self.length = float(input("Enter length: "))
        self.breadth = float(input("Enter breadth: "))

    def area(self):
        return self.length * self.breadth


# Creating first rectangle
print("Enter details of Rectangle 1")
r1 = Rectangle()
r1.get_dimensions()
a1 = r1.area()

# Creating second rectangle
print("\nEnter details of Rectangle 2")
r2 = Rectangle()
r2.get_dimensions()
a2 = r2.area()

# Displaying areas
print("\nArea of Rectangle 1:", a1)
print("Area of Rectangle 2:", a2)

# Comparing rectangles
if a1 > a2:
    print("Rectangle 1 has greater area")
elif a1 < a2:
    print("Rectangle 2 has greater area")
else:
    print("Both rectangles have equal area")

