class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y


def main():
    vector1 = Vector(1, 2)
    vector2 = Vector(3, 4)
    vector3 = vector1 + vector2

    print(vector3.x, vector3.y, vector1 == vector2)


if __name__ == "__main__":
    main()
