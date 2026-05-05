from math import pi


class Shape:
    def area(self):
        raise NotImplementedError("Subclasses must implement area().")

    def perimeter(self):
        raise NotImplementedError("Subclasses must implement perimeter().")


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return round(pi * self.radius * self.radius, 2)

    def perimeter(self):
        return round(2 * pi * self.radius, 2)


def main():
    shapes = [Rectangle(10, 5), Circle(7)]
    for shape in shapes:
        print(shape.area())


if __name__ == "__main__":
    main()
