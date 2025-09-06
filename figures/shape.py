from abc import ABC, abstractmethod

class Shape(ABC):
    """
    Абстрактный базовый класс для фигур
    """
    @abstractmethod
    def area(self) -> float:
        """
        Расчет площади фигуры
        """
        pass

    @abstractmethod
    def __str__(self) -> str:
        """
        Строковое представление фигуры
        """
        ...