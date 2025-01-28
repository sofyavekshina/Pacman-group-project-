from .character import Character, CHARACTER_SPEED
#from .field import Field, OFFSET
import pyray
from .colors import PACMAN_COLOR
CELL_SIZE = 32
PACMAN_SIZE = 22
OFFSET = CELL_SIZE * 3
class Pacman(Character):

  def draw(self):
    '''Отрисовка пакмана'''
    pyray.draw_circle(int(OFFSET + self.x + PACMAN_SIZE // 2), int(OFFSET + self.y + PACMAN_SIZE // 2), PACMAN_SIZE // 2, PACMAN_COLOR)

  def update(self, dt : float):
    '''Обновление позиции пакмана'''
    if pyray.is_key_pressed(pyray.KeyboardKey.KEY_W):
      self.direction_x = 0
      self.direction_y = -1
    if pyray.is_key_pressed(pyray.KeyboardKey.KEY_A):
      self.direction_x = -1
      self.direction_y = 0
    if pyray.is_key_pressed(pyray.KeyboardKey.KEY_S):
      self.direction_x = 0
      self.direction_y = 1
    if pyray.is_key_pressed(pyray.KeyboardKey.KEY_D):
      self.direction_x = 1
      self.direction_y = 0

    if self.character_can_move(dt, self.direction_x, self.direction_y, PACMAN_SIZE):
      self.x += dt * self.direction_x * CHARACTER_SPEED
      self.y += dt * self.direction_y * CHARACTER_SPEED