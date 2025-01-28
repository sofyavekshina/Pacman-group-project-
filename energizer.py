import pyray
import random
import abc
from raylib import colors
from seed import *
class Energizer(AbstractFood):
    """Реализация энерджайзера"""

    def __init__(self, x: int, y: int, filename: str) -> None:
        self.filename : str = filename
        self.image : pyray.Image = pyray.load_image(self.filename)
        #self.texture : pyray.Texture = pyray.load_texture(self.filename)
        self.rect : pyray.Rectangle = pyray.Rectangle(x, y, self.image.width, self.image.height)


    def __eq__(self, other) -> bool:
        """Сравнение двух зёрен

        Args:
            other (_type_): другое зерно

        Returns:
            bool: значение выражения
        """

        return (
            self.filename == other.filename and
            self.rect.x == other.rect.x and
            self.rect.y == other.rect.y and
            self.rect.width == other.rect.width and
            self.rect.height == other.rect.height
        )

    def get_rect(self) -> pyray.Rectangle:
        """Получение хитбокса сущности

        Returns:
            pyray.Rectangle: хитбокс сущности
        """

        return self.rect

    def draw(self) -> None:
        """Отрисовка энерджайзера"""

        #pyray.draw_texture(self.texture, int(self.rect.x), int(self.rect.y), colors.WHITE)
        pyray.draw_rectangle(int(self.rect.x), int(self.rect.y), 15, 15 , colors.WHITE)

    def get_bonus(self) -> int:
        """Получение очков за съеденное зерно

        Returns:
            int: количество очков
        """

        return 50

class EnergizerList(AbstractFoodList):
    """Реализация списка энерджайзеров"""

    def __init__(self, n: int, filename: str) -> None:
        """Инициализация списка энерджайзеров

        Args:
            n (int): необходимое количество энерджайзеров
            filename (str) : название изображения для энерджайзеров
        """

        self.n: int = n
        self.energizer_list: list[AbstractFood] = []
        self.filename: str = filename
        for line in random.sample(range(1, 5), self.n):
            x_new: int
            y_new: int
            with open('energizer_coordinates.txt', 'r') as file:
                lines = file.readlines()
                x_new, y_new = map(int, lines[line - 1].strip().split(', '))
                self.energizer_list.append(Energizer(x_new, y_new, filename))

    def get_seeds(self) -> list[AbstractFood]:
        """Получение списка энерджайзеров

        Returns:
            list[AbstractFood]: Список энерджайзеров
        """

        return self.energizer_list

    def delete_seed(self, energizer: AbstractFood) -> None:
        """Удаление энерджайзера

        Args:
            Energizer(AbstractFood): Энерджайзер, который необходимо удалить
        """

        self.energizer_list.remove(energizer)

    def draw(self) -> None:
        """Отрисовка энерджайзера"""

        for energizer in self.energizer_list:
            energizer.draw()