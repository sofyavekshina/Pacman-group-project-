import pyray
import random
import abc
from raylib import colors
from raylib import *
class AbstractFood(abc.ABC):
    """Абстракция класса сущности"""

    @abc.abstractmethod
    def __init__(self, x : int, y : int, filename : str) -> None:
        """Инициализация одной сущности

        Args:
            x (int): координата сущности по оси x
            y (int): координата сущности по оси y
            filename (str) : название изображения
        """

        self.filename : str
        self.image : pyray.Image
        self.texture : pyray.Texture
        self.rect : pyray.Rectangle

    @abc.abstractmethod
    def __eq__(self, other) -> bool:
        """Сравнение двух сущностей

        Args:
            other (_type_): другая сущность

        Returns:
            bool: значение выражения
        """

    @abc.abstractmethod
    def get_rect(self) -> pyray.Rectangle:
        """Получение хитбокса сущности

        Returns:
            pyray.Rectangle: хитбокс сущности
        """

    @abc.abstractmethod
    def draw(self) -> None:
        """Отрисовка сущности"""

    @abc.abstractmethod
    def get_bonus(self) -> int:
        """Получение очков за съеденную сущность

        Returns:
            int: количество очков
        """

class Seed(AbstractFood):
    """Реализация зерна"""

    def __init__(self, x : int, y : int, filename : str) -> None:
        """Инициализация одного зерна

        Args:
            x (int): координата зерна по оси x
            y (int): координата зерна по оси y
            filename (str) : название изображения
        """


        self.filename : str = filename
        self.image : pyray.Image = pyray.load_image(self.filename)
        #self.texture : pyray.Texture = pyray.load_texture_from_image(self.image)
        self.rect : pyray.Rectangle = pyray.Rectangle(x, y, self.image.width, self.image.height)

    def __eq__(self, other) -> bool:
        """Сравнение двух зёрен

        Args:
            other (_type_): другое зерно

        Returns:
            bool: значение выражения
        """

        return self.filename == other.filename and self.rect.x == other.rect.x and self.rect.y == other.rect.y and self.rect.width == other.rect.width and self.rect.height == other.rect.height

    def get_rect(self) -> pyray.Rectangle:
        """Получение хитбокса зерна

        Returns:
            pyray.Rectangle: хитбокс зерна
        """

        return self.rect

    def draw(self) -> None:
        """Отрисовка зерна"""

        #pyray.draw_texture(self.texture, int(self.rect.x), int(self.rect.y), colors.WHITE)
        pyray.draw_rectangle(int(self.rect.x), int(self.rect.y), 10, 10, colors.WHITE)

    def get_bonus(self) -> int:
        """Получение очков за съеденное зерно

        Returns:
            int: количество очков
        """

        return 10

class AbstractFoodList(abc.ABC):
    """Абстракция списка сущностей"""

    @abc.abstractmethod
    def __init__(self, n : int, filename : str) -> None:
        """Инициализация списка сущностей

        Args:
            n (int): необходимое количество сущностей
            filename (str) : название изображения для сущностей
        """

        self.n : int = n
        self.seed_list : list[AbstractFood]
        self.filename : str

    @abc.abstractmethod
    def get_seeds(self) -> list[AbstractFood]:
        """Получение списка сущностей

        Returns:
            list[AbstractFood]: Список сущностей
        """

    @abc.abstractmethod
    def delete_seed(self, seed : AbstractFood) -> None:
        """Удаление сущности

        Args:
            Seed (AbstractFood): Сущность, которую необходимо удалить
        """

    @abc.abstractmethod
    def draw(self) -> None:
        """отрисовка зерен"""
        

class SeedList(AbstractFoodList):
    """Реализация списка зёрен"""

    def __init__(self, n : int, filename : str) -> None:
        """Инициализация списка зёрен

        Args:
            n (int): необходимое количество зёрен
            filename (str) : название изображения для зёрен
        """

        self.n : int = n
        self.seed_list : list[AbstractFood] = []
        self.filename : str = filename
        for line in random.sample(range(1, 324), self.n):
            x_new : int
            y_new : int
            with open('seed_coordinates.txt', 'r') as file:
                lines = file.readlines()
                x_new, y_new = map(int, lines[line - 1].strip().split(', '))
                self.seed_list.append(Seed(x_new, y_new, filename))

    def get_seeds(self) -> list[AbstractFood]:
        """Получение списка зёрен

        Returns:
            list[AbstractFood]: Список зёрен
        """

        return self.seed_list

    def delete_seed(self, seed : AbstractFood) -> None:
        """Удаление зерна

        Args:
            Seed (AbstractFood): Зерно, которое необходимо удалить
        """

        self.seed_list.remove(seed)

    def draw(self) -> None:
        """отрисовка зерен"""
        for seed in self.seed_list:
            seed.draw()
