from .shape import Shape

import math

class Triangle(Shape):
    """
    Конструктор класса треугольника
    """
    def __init__(self, side_a: float, side_b: float, side_c: float) -> None:
        self._side_a = side_a
        self._side_b = side_b
        self._side_c = side_c

    def perimeter(self) -> float:
        return self._side_a + self._side_b + self._side_c

    def area(self) -> float:
        s = self.perimeter() / 2
        return math.sqrt(s * (s - self._side_a) * (s - self._side_b) * (s - self._side_c))

    def __str__(self):
        return f"Треугольник со сторонами: {self._side_a}, {self._side_b}, {self._side_c}"

    def is_right_triangle(self) -> bool:
        """
        Проверяет, является ли треугольник прямоугольным.
        """
        sides = sorted([self._side_a, self._side_b, self._side_c])
        a, b, c = sides

        return math.isclose(a ** 2 + b ** 2, c ** 2, rel_tol=1e-9)

