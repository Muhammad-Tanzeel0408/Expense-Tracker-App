from abc import ABC, abstractmethod  # ABC Abstract Base Class


class Shape(ABC):
    @abstractmethod
    def area(self):  # internal structure hidden of this class
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * 2


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * 4


circle = Circle(6)
print("Area of the Circle is ", circle.area())

square = Square(8)
print("Area of Square is ", square.area())
