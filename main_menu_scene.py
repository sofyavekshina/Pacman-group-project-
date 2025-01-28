import pyray
from raylib import colors
from abc import *
from button import *
from block import Block
from text import Text
from abstract_scene import AbstractScene
from characters.colors import BLINKY_COLOR, PINKY_COLOR, CLYDE_COLOR, INKY_COLOR, PACMAN_COLOR
class SceneMenu(AbstractScene):
    def __init__ (self) -> None:
        super().__init__()
        self.buttons = [
            SceneButton(Text("Play", [6 * 32, 29 * 16], None, colors.WHITE, 64), Block(3 * 32, 14 * 32, 19 * 32, 3 * 32, colors.DARKBLUE), 2),
            SceneButton(Text("Records", [6 * 32, 37 * 16], None, colors.WHITE, 64), Block(3 * 32, 18 * 32, 19 * 32, 3 * 32, colors.DARKBLUE), 4),
            SceneButton(Text("Exit", [6 * 32, 45 * 16], None, colors.WHITE, 64), Block(3 * 32, 22 * 32, 19 * 32, 3 * 32, colors.DARKBLUE), 0),
                        ]
        
        self.structures = [
            Block(3 * 32, 3 * 32, 19 * 32, 6 * 32),
            Text("Pacman", [6 * 32, 4 * 32], None, colors.WHITE, 4 * 32),
            Block(7 * 32, 11 * 32, 32, 32, PACMAN_COLOR),
            Block(11 * 32, 11 * 32, 32, 32, BLINKY_COLOR),
            Block(13 * 32, 11 * 32, 32, 32, CLYDE_COLOR),
            Block(15 * 32, 11 * 32, 32, 32, PINKY_COLOR),
            Block(17 * 32, 11 * 32, 32, 32, INKY_COLOR),
            ]
    def check(self, dt) -> None:
        '''проверка всех кнопок сцены, нажата ли они и выполнение соответсвующих действий'''
        for button in self.buttons:
            if button.is_clicked():
                button.do()