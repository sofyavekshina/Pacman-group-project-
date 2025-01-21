import abc

from counter import Counter


class AbstractMap(abc.ABC):
    "абстрактный класс для карты"

    def __init__(self, height, width):
        """
            height  - высота
            width - ширина
        """
        self.height = height
        self.width = width
        self.grid = [[None for x in range(width)] for y in range(height)]
        self.points_counter = Counter(0)
        self.time = 0

    @abc.abstractmethod
    def draw(self):
        "чета отрисовывает"

    @abc.abstractmethod
    def start_game(self):
        "начинает игру"

    @abc.abstractmethod
    def end_game(self):
        "завершает игру"