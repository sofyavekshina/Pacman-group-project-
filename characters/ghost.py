from .character import Character, CHARACTER_SPEED
from .pacman import Character, Pacman, PACMAN_SIZE
#from .field import CELL_SIZE, Field, OFFSET
import pyray
from .colors import BLINKY_COLOR, PINKY_COLOR, INKY_COLOR, CLYDE_COLOR
from random import randint
CELL_SIZE = 32
GHOST_SIZE = 22
OFFSET = CELL_SIZE * 3
class Ghost(Character):
  '''Общий класс приведений'''
  pacman: Pacman
  color : tuple
  fear_mode: bool

  def __init__(self, x : float, y : float, field : list[list[str]], pacman: Pacman, color: tuple, fear_mode: bool = False):
    super().__init__(x, y, field)
    self.pacman = pacman
    self.color = color
    self.fear_mode = fear_mode

  def target(self):
    '''Определение x, y цели'''
    raise NotImplemented

  def draw(self):
    '''Отрисовка приведения'''
    pyray.draw_rectangle(int(OFFSET + self.x), int(OFFSET + self.y), GHOST_SIZE, GHOST_SIZE, self.color)

  def change_mode(self):
    '''Поменять режим страха вкл/выкл'''
    self.fear_mode = not self.fear_mode;

  def update(self, dt : float):
    '''Обновить позицию приведения'''
    if not self.fear_mode:
      ghost_rec = pyray.Rectangle(OFFSET + self.x, OFFSET + self.y, GHOST_SIZE, GHOST_SIZE)
      pacman_rec = pyray.Rectangle(OFFSET + self.pacman.x, OFFSET + self.pacman.y, PACMAN_SIZE, PACMAN_SIZE)
      if pyray.check_collision_recs(ghost_rec, pacman_rec):
        self.pacman.damage()

      min_dist_to_pacman : float = 1e9 #Просто большое число, гарантированно больше, чем расстояние до пакмана.
      min_dist_to_pacman_y = 0
      min_dist_to_pacman_x = 0

      for dir_y, dir_x in [[0, 1], [0, -1], [1, 0], [-1, 0]]:
        if self.character_can_move(dt, dir_x, dir_y, GHOST_SIZE):
          new_x = self.x + dt * dir_x * CHARACTER_SPEED
          new_y = self.y + dt * dir_y * CHARACTER_SPEED
          dist_to_pacman = (self.target()[0] - new_x)**2 + (self.target()[1] - new_y)**2
          if dist_to_pacman < min_dist_to_pacman:
            min_dist_to_pacman = dist_to_pacman
            min_dist_to_pacman_y = dir_y
            min_dist_to_pacman_x = dir_x

      self.direction_x = min_dist_to_pacman_x
      self.direction_y = min_dist_to_pacman_y
    else:
      max_dist_to_pacman : float = -1
      max_dist_to_pacman_y = 0
      max_dist_to_pacman_x = 0

      for dir_y, dir_x in [[0, 1], [0, -1], [1, 0], [-1, 0]]:
        if self.character_can_move(dt, dir_x, dir_y, GHOST_SIZE):
          new_x = self.x + dt * dir_x * CHARACTER_SPEED
          new_y = self.y + dt * dir_y * CHARACTER_SPEED
          dist_to_pacman = (self.target()[0] - new_x)**2 + (self.target()[1] - new_y)**2
          if dist_to_pacman > max_dist_to_pacman:
            max_dist_to_pacman = dist_to_pacman
            max_dist_to_pacman_y = dir_y
            max_dist_to_pacman_x = dir_x

      self.direction_x = max_dist_to_pacman_x
      self.direction_y = max_dist_to_pacman_y

    self.x += dt * self.direction_x * CHARACTER_SPEED
    self.y += dt * self.direction_y * CHARACTER_SPEED

class Blinky(Ghost):
  '''Класс красного приведения'''
  def __init__(self, x : float, y : float, field : list[list[str]], pacman: Pacman):
    super().__init__(x, y, field, pacman, BLINKY_COLOR)

  def target(self):
    '''Определение x, y цели'''
    return [self.pacman.x, self.pacman.y]

class Pinky(Ghost):
  '''Класс розового приведения'''
  def __init__(self, x : float, y : float, field : list[list[str]], pacman: Pacman):
    super().__init__(x, y, field, pacman, PINKY_COLOR)

  def target(self):
    '''Определение x, y цели'''
    return [self.pacman.x + self.pacman.direction_x * CELL_SIZE * 4, self.pacman.y + self.pacman.direction_y * CELL_SIZE * 4]

class Inky(Ghost):
  '''Класс голубого приведения'''
  def __init__(self, x : float, y : float, field : list[list[str]], pacman: Pacman):
    super().__init__(x, y, field, pacman, INKY_COLOR)

  def target(self):
    '''Определение x, y цели'''
    cell_x = self.pacman.x + self.pacman.direction_x * CELL_SIZE * 2
    cell_y = self.pacman.y + self.pacman.direction_y * CELL_SIZE * 2 # на 2 впереди пакмана
    dist_to_cell_x = (self.pacman.x - cell_x) * 2
    dist_to_cell_y = (self.pacman.y - cell_y) * 2
    return [self.pacman.x + dist_to_cell_x, self.pacman.y + dist_to_cell_y]

class Clyde(Ghost):
  '''Класс зеленого/оранжевого приведения'''
  def __init__(self, x : float, y : float, field : list[list[str]], pacman: Pacman):
    super().__init__(x, y, field, pacman, CLYDE_COLOR)
    self.random = randint(1, 3);

  def target(self):
    '''Определение x, y цели'''
    return [self.pacman.x - self.pacman.direction_x * CELL_SIZE * self.random, self.pacman.y - self.pacman.direction_y * CELL_SIZE * self.random]