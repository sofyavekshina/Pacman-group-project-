import pyray
from raylib import colors
from raylib.colors import BLACK
from abstract_scene import AbstractScene

class Exit(AbstractScene):
    '''класс выхода из игры'''
    def __init__(self) -> None:
        super().__init__()
    def check(self, dt) -> str:
        return 'exit'