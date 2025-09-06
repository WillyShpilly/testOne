from figures import Triangle, Circle

if __name__ == "__main__":
    t = Triangle(3, 4, 5)
    print(t)
    help(Triangle.area)
    x = Circle(5)
    print(x.area())

    shapes = [x,t]

    for shape in shapes:
        print(shape.area())
        print(shape)

    print(t.is_right_triangle())