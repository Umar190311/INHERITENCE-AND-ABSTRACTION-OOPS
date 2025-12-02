from abc import ABC, abstractmethod
import math

class Polygon(ABC):

    @abstractmethod
    def area(self):
        pass

# DIFFERENT CLASSES FOR DEIFFERENT SHAPES

class Triangle(Polygon):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    
    def area(self):
        return 0.5 * self.base * self.height


class Rectangle(Polygon):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    
    def area(self):
        return self.length * self.width


class Square(Polygon):
    def __init__(self, side):
        self.side = side
    
    def area(self):
        return self.side ** 2


class Circle(Polygon):    #not polygon but i am using it because it is common
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return math.pi * self.radius * self.radius


class Pentagon(Polygon):
    def __init__(self, side):
        self.side = side
    
    def area(self):
        # Regular pentagon formula
        return (5 * self.side * self.side) / (4 * math.tan(math.pi / 5))


def main():

    print("\n===== POLYGON AREA CALCULATOR =====")
    print("1. Triangle")
    print("2. Rectangle")
    print("3. Square")
    print("4. Circle")
    print("5. Pentagon")

    choice = int(input("Choose a polygon (1–5): "))

    if choice == 1:
        b = float(input("Enter base: "))
        h = float(input("Enter height: "))
        shape = Triangle(b, h)

    elif choice == 2:
        l = float(input("Enter length: "))
        w = float(input("Enter width: "))
        shape = Rectangle(l, w)

    elif choice == 3:
        s = float(input("Enter side: "))
        shape = Square(s)

    elif choice == 4:
        r = float(input("Enter radius: "))
        shape = Circle(r)

    elif choice == 5:
        s = float(input("Enter side length: "))
        shape = Pentagon(s)

    else:
        print("Invalid choice.")
        return
    
    print("\nArea =", shape.area())


# Run the program
main()
