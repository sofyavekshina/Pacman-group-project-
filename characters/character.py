from .core import Entity
import pyray
#from .field import Field, WALL

CHARACTER_SPEED = 70
CELL_SIZE = 32
WALL = 'w'
class Character(Entity):
  '''Класс персонажа'''

  x : float
  y : float
  direction_x : int #-1, 0, 1
  direction_y : int #-1, 0, 1
  field : list[list[str]]

  def __init__(self, x : float, y : float, field  : list[list[str]]):
    self.x = x
    self.y = y
    self.direction_x = 0
    self.direction_y = 0
    self.field = field
  
  def update(self, dt : float):
    '''Обновление позиции персонажа'''
    self.x += dt * self.direction_x * CHARACTER_SPEED
    self.y += dt * self.direction_y * CHARACTER_SPEED

  def character_can_move(self, dt : float, direction_x: float, direction_y : float, character_size : int):
    """Проверка, может ли персонаж двигаться в указанном направлении"""
    for i in range(2):
      for j in range(2):
        new_x = self.x + dt * direction_x * CHARACTER_SPEED + i * (character_size - 1)
        new_y = self.y + dt * direction_y * CHARACTER_SPEED + j * (character_size - 1)
        
        new_cell_x = int(new_x // CELL_SIZE)
        new_cell_y = int(new_y // CELL_SIZE)
        print(new_cell_x, new_cell_y)
        if self.field[new_cell_y][new_cell_x] == WALL:
          return False
    return True