import abc
import pyray
from raylib import colors

class Wall:
    """Класс стены уровня
    """
    def __init__(self, x, y, width = 32, height = 32) -> None:
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.colors = colors.BLUE
    def draw_wall(self):
        pyray.draw_rectangle(self.x, self.y, self.width, self.height, self.colors)

class Walls:
    """Класс списка стен уровня
    """
    def __init__(self, list_walls) -> None:
        self._list_walls = list_walls
    def get_list_walls(self) -> list:
        return self._list_walls
    def ad_wall(self, new_wall):
        self._list_walls.append(new_wall)
    def draw_walls(self):
        for wall in self._list_walls:
            wall.draw_wall()


class AbstarctWallMap(abc.ABC):
    """Абстракция игрового поля
    """
    def __init__(self, x, y, width = 608, height = 704, side_of_square = 32) -> None:
        self.borders = [
            Wall(x, y, width, side_of_square),
            Wall(x, y + height - side_of_square, width, side_of_square),
            Wall(x, y, side_of_square, height),
            Wall(x + width - side_of_square, y, side_of_square, height),
        ]
        self.walls = [
            Walls(self.borders),
        ]
    @abc.abstractmethod
    def draw_map(self):
        for walls in self.walls:
            walls.draw_walls()
    @abc.abstractmethod
    def get_list_walls(self):
        pass

class WallMapLevel1(AbstarctWallMap):
    """Всё поле игры в целом
    """
    def __init__(self, x, y) -> None:
        # Границы игрового поля
        super().__init__(x, y, 608, 704, 32)
        side = 32
        # Верхняя часть игрового поля
        self.upper_part_of_map = [
            Wall(x + 2*side, y + 2*side, 3*side, 2*side),
            Wall(x + 6*side, y + 2*side, 2*side, 2*side),
            Wall(x + 9*side, y + 1*side, 1*side, 3*side),
            Wall(x + 2*side, y + 2*side, 3*side, 2*side),
            Wall(x + 11*side, y + 2*side, 2*side, 2*side),
            Wall(x + 14*side, y + 2*side, 3*side, 2*side),

            Wall(x + 2*side, y + 5*side, 2*side, 1*side),
            Wall(x + 7*side, y + 5*side, 5*side, 1*side),
            Wall(x + 15*side, y + 5*side, 2*side, 1*side),
            Wall(x + 1*side, y + 7*side, 3*side, 3*side),
            Wall(x + 15*side, y + 7*side, 3*side, 3*side),
            Wall(x + 5*side, y + 5*side, 1*side, 5*side),
            Wall(x + 13*side, y + 5*side, 1*side, 5*side),
            Wall(x + 6*side, y + 7*side, 2*side, 1*side),
            Wall(x + 9*side, y + 6*side, 1*side, 2*side),
            Wall(x + 11*side, y + 7*side, 2*side, 1*side),
        ]
        
        # Комната призраков
        self.ghost_room = [
            Wall(x + 7*side, y + 9*side, 2*side, 1*side),
            Wall(x + 10*side, y + 9*side, 2*side, 1*side),
            Wall(x + 7*side, y + 10*side, 1*side, 1*side),
            Wall(x + 11*side, y + 10*side, 1*side, 1*side),
            Wall(x + 7*side, y + 11*side, 5*side, 1*side),
        ]
        
        # Нижняя часть игрового поля
        self.lower_part_of_map = [
            Wall(x + 1*side, y + 11*side, 3*side, 3*side),
            Wall(x + 15*side, y + 11*side, 3*side, 3*side),
            Wall(x + 5*side, y + 11*side, 1*side, 3*side),
            Wall(x + 13*side, y + 11*side, 1*side, 3*side),
            Wall(x + 7*side, y + 13*side, 5*side, 1*side),

            Wall(x + 2*side, y + 15*side, 2*side, 1*side),
            Wall(x + 5*side, y + 15*side, 3*side, 1*side),
            Wall(x + 9*side, y + 14*side, 1*side, 2*side),
            Wall(x + 11*side, y + 15*side, 3*side, 1*side),
            Wall(x + 15*side, y + 15*side, 2*side, 1*side),

            Wall(x + 1*side, y + 17*side, 1*side, 1*side),
            Wall(x + 3*side, y + 16*side, 1*side, 2*side),
            Wall(x + 5*side, y + 17*side, 1*side, 2*side),
            Wall(x + 7*side, y + 17*side, 5*side, 1*side),
            Wall(x + 13*side, y + 17*side, 1*side, 2*side),
            Wall(x + 15*side, y + 16*side, 1*side, 2*side),
            Wall(x + 17*side, y + 17*side, 1*side, 1*side),

            Wall(x + 9*side, y + 18*side, 1*side, 2*side),
            Wall(x + 2*side, y + 19*side, 6*side, 1*side),
            Wall(x + 11*side, y + 19*side, 6*side, 1*side),
        ]
        
        self.walls.append(Walls(self.upper_part_of_map))
        self.walls.append(Walls(self.ghost_room))
        self.walls.append(Walls(self.lower_part_of_map))

    def draw_map(self):
        for walls in self.walls:
            walls.draw_walls()

    def get_list_walls(self):
        l =[
            ["wwwwwwwwwwwwwwwwwww"],
            ["w........w........w"],
            ["w.www.ww.w.ww.www.w"],
            ["w.www.ww.w.ww.www.w"],
            ["w.................w"],
            ["w.ww.w.wwwww.w.ww.w"],
            ["w....w...w...w....w"],
            ["wwww.www.w.www.wwww"],
            ["wwww.w.......w.wwww"],
            ["wwww.w.ww.ww.w.wwww"],
            ["w......w...w......w"],
            ["wwww.w.wwwww.w.wwww"],
            ["wwww.w.......w.wwww"],
            ["wwww.w.wwwww.w.wwww"],
            ["w........w........w"],
            ["w.ww.www.w.www.ww.w"],
            ["w..w...........w..w"],
            ["ww.w.w.wwwww.w.w.ww"],
            ["w....w...w...w....w"],
            ["w.wwwwww.w.wwwwww.w"],
            ["w.................w"],
            ["wwwwwwwwwwwwwwwwwww"],
            ]
        return l;

