import abc
import pyray
from raylib import colors

class Wall:
    """Класс стены уровня
    """
    def __init__(self, x, y, width = 20, height = 20) -> None:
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
    def __init__(self) -> None:
        self.borders = [
            Wall(20, 95, 410, 5),
            Wall(20, 100, 5, 400),
            Wall(20, 500, 410, 5),
            Wall(425, 100, 5, 400),
        ]
        self.walls = [
            Walls(self.borders),
        ]
    @abc.abstractmethod
    def draw_map(self):
        for walls in self.walls:
            walls.draw_walls()

class WallMapLevel1(AbstarctWallMap):
    """Всё поле игры в целом
    """
    def __init__(self) -> None:
        # Границы игрового поля
        super().__init__()

        # Верхняя часть игрового поля
        self.upper_part_of_map = [
            Wall(220, 100, 10, 50),

            Wall(55, 130, 40, 20),
            Wall(125, 130, 65, 20),

            Wall(355, 130, 40, 20),
            Wall(260, 130, 65, 20),

            Wall(55, 180, 40, 10),
            Wall(355, 180, 40, 10),

            Wall(165, 180, 120, 10),
            Wall(220, 190, 10, 40),

            Wall(25, 220, 70, 50),
            Wall(355, 220, 70, 50),

            Wall(125, 180, 10, 90),
            Wall(315, 180, 10, 90),
            Wall(135, 220, 40, 10),
            Wall(275, 220, 40, 10),
        ]

        # Комната призраков
        self.ghost_room = [
            Wall(165, 260, 45, 5),
            Wall(240, 260, 45, 5),
            Wall(165, 305, 120, 5),
            Wall(165, 265, 5, 40),
            Wall(280, 265, 5, 40),
        ]

        # Нижняя часть игрового поля
        self.lower_part_of_map = [
            Wall(25, 300, 70, 50),
            Wall(355, 300, 70, 50),
            Wall(125, 300, 10, 50),
            Wall(315, 300, 10, 50),

            Wall(165, 340, 120, 10),
            Wall(220, 350, 10, 40),
            Wall(165, 420, 120, 10),
            Wall(220, 430, 10, 40),

            Wall(55, 380, 40, 10),
            Wall(85, 390, 10, 40),
            Wall(125, 380, 65, 10),

            Wall(355, 380, 40, 10),
            Wall(355, 390, 10, 40),
            Wall(260, 380, 65, 10),

            Wall(25, 420, 30, 10),
            Wall(395, 420, 30, 10),

            Wall(125, 420, 10, 40),
            Wall(55, 460, 135, 10),

            Wall(315, 420, 10, 40),
            Wall(260, 460, 135, 10),
        ]

        self.walls.append(Walls(self.upper_part_of_map))
        self.walls.append(Walls(self.ghost_room))
        self.walls.append(Walls(self.lower_part_of_map))

    def draw_map(self):
        for walls in self.walls:
            walls.draw_walls()

def main():
    width = 450
    height = 600
    wallmap = WallMapLevel1()
    pyray.init_window(width, height, "Pacman")
    while not pyray.window_should_close():
        pyray.begin_drawing()
        pyray.clear_background(colors.BLACK)
        wallmap.draw_map()
        pyray.end_drawing()
    pyray.close_window()

if __name__ == "__main__":
    main()
