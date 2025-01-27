from abstract_scene import AbstractScene
from characters.ghost import Blinky, Pinky, Inky, Clyde
from characters.pacman import Pacman
from energizer import Energizer, EnergizerList
from seed import SeedList
from wall import WallMapLevel1


# Класс сцены игрового процесса
class GameScene(AbstractScene):
    def __init__(self):
        AbstractScene.__init__(self)

        field = WallMapLevel1(3 * 32, 3 * 32)
        pacman = Pacman(9 * 32, 16 * 32, field.get_list_walls())

        self.add_structures(field)
        self.add_structures(SeedList(323, 'textures\\seed.jpg'))
        self.add_structures(EnergizerList(4, 'textures\\energizer.jpg'))

        self.add_structures(pacman)
        self.add_structures(Blinky(9 * 32, 8 * 32, field.get_list_walls(), pacman))
        self.add_structures(Pinky(9 * 32, 10 * 32, field.get_list_walls(), pacman))
        self.add_structures(Inky(10 * 32, 10 * 32, field.get_list_walls(), pacman))
        self.add_structures(Clyde(8 * 32, 10 * 32, field.get_list_walls(), pacman))



    def check_buttons(self):
        for button in self.buttons:
            if button.is_clicked():
                button.do()

    def draw(self):
        AbstractScene.draw(self)


# Функции для кнопок
