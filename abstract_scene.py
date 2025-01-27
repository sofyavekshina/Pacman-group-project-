import re
from re import Pattern

import pyray
from raylib import colors
from abc import *
from abstract_button import AbstractButton
from button import *
from characters.core import Entity
from counter import Counter
from block import Block
from text import Text
from history import History
from wall import AbstarctWallMap


class AbstractScene(ABC):
    '''абстрактный класс сцены'''
    def __init__ (self, width : int = 800, height : int = 896, background_color = colors.BLACK) -> None:
        '''
        :param width: ширина сцены
        :param height: высота сцены
        :param background_color: цвет фона
        '''
        self.buttons = []
        self.structures = []
        self.width = width
        self.height = height
        self.background_color = background_color
    @abstractmethod
    def check_buttons(self):
        '''проверка всех кнопок сцены, нажата ли они и выполнение соответсвующих действий'''
        pass
    def add_button(self, button : AbstractButton) -> None:
        '''добавление кнопки на сцену'''
        self.buttons.append(button)
    def add_structures(self, structure : any) -> None:
        '''добавление какой-либо сущности на сцену: текст, блок, счетчик, историю и проч.'''
        self.structures.append(structure)
    def draw(self) -> None:
        '''отрисовка сцены'''
        pyray.clear_background(self.background_color)
        for button in self.buttons:
            button.draw()
        for struct in self.structures:
            # поиск всех методов отрисовки
            # ооп 🔥
            draw_methods = [getattr(struct, name) for name in dir(struct) if callable(getattr(struct, name)) and re.search(".*draw.*", name)]
            for method in draw_methods:
                method()
