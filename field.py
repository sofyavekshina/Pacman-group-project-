from .core import Entity
import pyray
from .colors import WALL_COLOR

DEFAULT_PLAN = [
            "wwwwwwwwwwwwwwwwwww",
            "w........w........w",
            "w.www.ww.w.ww.www.w",
            "w.www.ww.w.ww.www.w",
            "w.................w",
            "w.ww.w.wwwww.w.ww.w",
            "w....w...w...w....w",
            "wwww.www.w.www.wwww",
            "wwww.w.......w.wwww",
            "wwww.w.ww.ww.w.wwww",
            "w......w...w......w",
            "wwww.w.wwwww.w.wwww",
            "wwww.w.......w.wwww",
            "wwww.w.wwwww.w.wwww",
            "w........w........w",
            "w.ww.www.w.www.ww.w",
            "w..w...........w..w",
            "ww.w.w.wwwww.w.w.ww",
            "w....w...w...w....w",
            "w.wwwwww.w.wwwwww.w",
            "w.................w",
            "wwwwwwwwwwwwwwwwwww",
            ]

CELL_SIZE = 32
WALL = 'w'
OFFSET = CELL_SIZE * 3

class Field(Entity):
  '''Класс поля = стен'''

  plan : list[str]

  def __init__(self, plan: list[str]):
    self.plan = plan

  def draw(self):
    '''Отрисовка поля = стен'''
    for y, row in enumerate(self.plan):
      for x, el in enumerate(row):
        if (el == WALL):
          pyray.draw_rectangle(OFFSET + x * CELL_SIZE, OFFSET + y * CELL_SIZE, CELL_SIZE, CELL_SIZE, WALL_COLOR)


  
