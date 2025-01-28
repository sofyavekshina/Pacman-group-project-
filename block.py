import pyray
from raylib import colors
class Block():
    '''класс блока - прямоугольника'''
    def __init__(self, x : int = 0, y : int = 0, width : int = 32, height : int = 32, color = colors.LIGHTGRAY):
        self.position = (x, y)
        self.height = height
        self.width = width
        self.color = color
    
    def get_block(self) -> pyray.Rectangle:
        return pyray.Rectangle(self.position[0], self.position[1], self.width, self.height)

    def draw(self):
        pyray.draw_rectangle_rec(self.get_block(), self.color)