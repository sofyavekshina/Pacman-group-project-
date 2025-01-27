from raylib import colors

import block
from abstract_scene import AbstractScene
from characters.ghost import Blinky, Pinky, Inky, Clyde
from characters.pacman import Pacman
from counter import Counter
from energizer import Energizer, EnergizerList
from seed import SeedList
from wall import WallMapLevel1


# Класс сцены игрового процесса
class GameScene(AbstractScene):
    def __init__(self):
        AbstractScene.__init__(self)

        field = WallMapLevel1(3 * 32, 3 * 32)
        pacman = Pacman(9 * 32, 16 * 32, field.get_list_walls(), 3, 1.5)

        self.add_structures(field)

        self.seed_list = SeedList(323, 'textures\\seed.jpg')
        self.energizer_list = EnergizerList(4, 'textures\\energizer.jpg')
        self.add_structures(self.seed_list)
        self.add_structures(self.energizer_list)

        self.add_structures(pacman)
        self.add_structures(Blinky(9 * 32, 8 * 32, field.get_list_walls(), pacman))
        self.add_structures(Pinky(9 * 32, 10 * 32, field.get_list_walls(), pacman))
        self.add_structures(Inky(10 * 32, 10 * 32, field.get_list_walls(), pacman))
        self.add_structures(Clyde(8 * 32, 10 * 32, field.get_list_walls(), pacman))

        self.health_counter = Counter(3, "hp", block.Block(0, 0, 608, 32, (0, 0, 0, 0)))
        self.score_counter = Counter(0, "score", block.Block(0, 36, 608, 32, (0, 0, 0, 0)))
        self.add_structures(self.health_counter)
        self.add_structures(self.score_counter)

    def draw(self):
        AbstractScene.draw(self)


# Функции для кнопок
