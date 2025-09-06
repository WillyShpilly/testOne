from .shape import Shape

import math

class Circle(Shape):
    def __init__(self, radius: float) -> None:
        """
        Конструктор класса круга.
        """
        self._radius = radius


    def area(self) -> float:
        return math.pi * self._radius ** 2


    def __str__(self):
        return f"Круг с радиусом: {self._radius}"